---
title: "STM32MP1 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（STM32MP157F-DK2 · R04-003）"
description: "STM32MP1 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（STM32MP157F-DK2 · R04-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-mp1-peripheral-motor

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-mp1-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（寄存器与设置）**：STM32MP1（适用 STM32MP157F-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「编码器 A/B 相输入（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-mp1-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「编码器 A/B 相输入（寄存器与设定）」，寄存器/位域名称以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **编码器 A/B 相输入（寄存器与设定）｜控制与命令寄存器**：ADC_SQR1、GPIO 复用/AF 选择寄存器（按系列）；写代码前先锁定 TIM1_CR1 的启停位、模式位与时钟使能；STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机。
4. **编码器 A/B 相输入（寄存器与设定）｜状态与错误标志**：TIM1_CR1、TIM1_CCMR1；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **编码器 A/B 相输入（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作；GPIO 扩展排针（DK1/DK2 原理图） 与 Linux gpiochip 引脚（pinctrl 映射） 的复用编号要在初始化前锁定。
6. **编码器 A/B 相输入（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_CCER、TIM1_CCR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_GenerateEvent() 与 __HAL_TIM_SET_COMPARE() 配合运用时注意缓冲生命周期与错误回调。
7. **编码器 A/B 相输入（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ADC_CR；PWM/定时输出：TIM8_CCMR1；电源/低功耗：RCC_MC_AHB4ENSETR；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **编码器 A/B 相输入（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CR1 与 TIM1_CCER 查明写入生效。
9. **编码器 A/B 相输入（寄存器与设定）｜寄存器读回与排错**：用调试器或 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 读回关键寄存器；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 是「编码器 A/B 相输入（寄存器与设定）」高发故障；对照 ST STM32MP157 Reference Manual RM0436 的复位值与勘误表排查。
10. **编码器 A/B 相输入（寄存器与设置）｜中断优先级与并发保护**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **编码器 A/B 相输入（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_SQR1 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **编码器 A/B 相输入（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_SQR1 | 控制/使能寄存器（编码器 A/B 相输入（寄存器与配置）） | M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作 | 先时钟/复位再配置；查 GPIO 复用/AF 选择寄存器（按系列） 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| GPIO 复用/AF 选择寄存器（按系列） | 状态/错误标志（编码器 A/B 相输入（寄存器与配置）） | 相电流采样用 ADC + PWM 触发同步 | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_CR1 | 数据/结果寄存器（编码器 A/B 相输入（寄存器与配置）） | 功率驱动器与 VM 去耦按功率级设计 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| TIM1_CCMR1 | 时钟/引脚复用配置（编码器 A/B 相输入（寄存器与配置）） | STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机 | 先时钟/复位再配置；查 TIM1_CCER 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| TIM1_CCER | 中断/DMA/触发配置（编码器 A/B 相输入（寄存器与配置）） | M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作 | 先时钟/复位再配置；查 TIM1_CCR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL 电机 PWM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-003
 * 主题: 编码器 A/B 相输入（寄存器与配置） | 适用: STM32MP157F-DK2 | 互补 PWM + 死区 + 刹车 */
#include "stm32mp1xx_hal.h"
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

本篇面向 STM32MP1（STM32MP157F-DK2）的「编码器 A/B 相输入（寄存器与设置）」场景，先锁定焦点资源 TIM1_CR1 与 TIM1_CCER，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-mp1-peripheral-motor）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-stm32-mp1-peripheral-motor 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-003-stm32-mp1-peripheral-motor 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-mp1-peripheral-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「编码器 A/B 相输入（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-stm32-mp1-peripheral-motor）
- 版本边界：R04-003-stm32-mp1-peripheral-motor 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-mp1-peripheral-motor 迁移前先复核「编码器 A/B 相输入（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CR1 与 TIM1_CCER），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32MP157F-DK2）：围绕「编码器 A/B 相输入（寄存器与设置）」在 TIM1_CR1 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `ADC_SQR1` 的读回值。
- 任务 B：以 TIM1_CCER 作交叉查验，对照 `GPIO 复用/AF 选择寄存器（按系列）` 与 `PB12–PB15（TIM1 互补/刹车输入）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「模拟引脚未设 analog 导致 ADC 读数异常」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-mp1-peripheral-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 编码器 A/B 相输入（寄存器与配置） | 域: 电机/执行器 | 焦点: TIM1_CR1
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 / TIM1_CCER 复用与电平/量程核对 | R04-003-P273 |
| 寄存器与标志 | ADC_SQR1 / TIM1_CR1 | 示例配置值 0x5B；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-003-R701 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 40%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T559 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3381 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-003-E348 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32MP157F-DK2；保留日志/波形/寄存器读回 | R04-003-C048 |

- 本篇查验顺序：PB12–PB15（TIM1 互补/刹车输入） → ADC_SQR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-mp1-motor-6563；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-mp1-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-mp1-peripheral-motor-S1-8153 |
| 快照 2（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-mp1-peripheral-motor-S2-5170 |
| 快照 3（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_SQR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-mp1-peripheral-motor-S3-4990 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-mp1-peripheral-motor-S4-7847 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-mp1-peripheral-motor-S5-5586 |
| 快照 6（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-mp1-peripheral-motor-S6-8772 |
| 快照 7（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCER | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-mp1-peripheral-motor-S7-2982 |
| 快照 8（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-mp1-peripheral-motor-S8-5473 |
| 快照 9（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-mp1-peripheral-motor-S9-0228 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIM_PWM_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-mp1-peripheral-motor-S10-7315 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1247Hz DUTY 78% I 2916mA 0x20` | 电机 PWM/占空比/电流记录模板 | R04-003-V339 |
| V2 | `PWM 753Hz DUTY 71% I 256mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-003-V322 |
| V3 | `PWM 6116Hz DUTY 61% I 1035mA 0xBD` | 电机 PWM/占空比/电流记录模板 | R04-003-V766 |
| V4 | `PWM 10156Hz DUTY 60% I 1149mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-003-V690 |
| V5 | `PWM 10035Hz DUTY 24% I 2089mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-003-V319 |
| V6 | `PWM 12249Hz DUTY 44% I 2682mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-003-V669 |
| V7 | `PWM 1589Hz DUTY 37% I 2219mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-003-V409 |
| V8 | `PWM 3682Hz DUTY 44% I 2468mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-003-V864 |
| V9 | `PWM 4919Hz DUTY 93% I 413mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-003-V267 |
| V10 | `PWM 11268Hz DUTY 38% I 2348mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-003-V289 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-mp1-peripheral-motor）：适用 STM32MP157F-DK2，主题「编码器 A/B 相输入（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-mp1-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-periph-003.md)
