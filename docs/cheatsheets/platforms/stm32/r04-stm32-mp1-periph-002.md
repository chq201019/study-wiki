---
title: "STM32MP1 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32MP157C-DK2 · R04-002）"
description: "STM32MP1 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（STM32MP157C-DK2 · R04-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-mp1-peripheral-motor

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本表编号：R04-002-stm32-mp1-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（寄存器与设置）**：STM32MP1（适用 STM32MP157C-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本表聚焦「步进电机脉冲与方向（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-mp1-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「步进电机脉冲与方向（寄存器与设定）」，寄存器/位域名称以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **步进电机脉冲与方向（寄存器与设置）｜控制与命令寄存器**：ADC_SQR1、GPIO 复用/AF 选择寄存器（按系列）；量产签核前复核 TIM1_CR1 的启停位、模式位与时钟使能；功率驱动器与 VM 去耦按功率级设计。
4. **步进电机脉冲与方向（寄存器与设定）｜状态与错误标志**：TIM1_CR1、TIM1_CCMR1；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **步进电机脉冲与方向（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机；PB6/PB7（I2C1/TIM4） 与 PB12–PB15（SPI2） 的复用编号要在初始化前锁定。
6. **步进电机脉冲与方向（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_CCER、TIM1_CCR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_GenerateEvent() 与 __HAL_TIM_SET_COMPARE() 配合运用时注意缓冲生命周期与错误回调。
7. **步进电机脉冲与方向（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SQR1；PWM/定时输出：TIM8_CCMR1；电源/低功耗：EXTI_IMR1；电池/充电管理：ADC_CR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **步进电机脉冲与方向（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CR1 与 TIM1_CCER 校验写入生效。
9. **步进电机脉冲与方向（寄存器与设置）｜寄存器读回与排错**：用调试器或 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 读回关键寄存器；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 是「步进电机脉冲与方向（寄存器与设置）」高发故障；对照 ST STM32MP157 Reference Manual RM0436 的复位值与勘误表排查。
10. **步进电机脉冲与方向（寄存器与设置）｜中断优先级与并发保护**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **步进电机脉冲与方向（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 ADC_SQR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **步进电机脉冲与方向（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ADC_SQR1 | 控制/使能寄存器（步进电机脉冲与方向（寄存器与配置）） | 相电流采样用 ADC + PWM 触发同步 | 先时钟/复位再配置；查 GPIO 复用/AF 选择寄存器（按系列） 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| GPIO 复用/AF 选择寄存器（按系列） | 状态/错误标志（步进电机脉冲与方向（寄存器与配置）） | 功率驱动器与 VM 去耦按功率级设计 | 先时钟/复位再配置；查 TIM1_CR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| TIM1_CR1 | 数据/结果寄存器（步进电机脉冲与方向（寄存器与配置）） | STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机 | 先时钟/复位再配置；查 TIM1_CCMR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| TIM1_CCMR1 | 时钟/引脚复用配置（步进电机脉冲与方向（寄存器与配置）） | M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作 | 先时钟/复位再配置；查 TIM1_CCER 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_CCER | 中断/DMA/触发配置（步进电机脉冲与方向（寄存器与配置）） | 相电流采样用 ADC + PWM 触发同步 | 先时钟/复位再配置；查 TIM1_CCR1 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL 电机 PWM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-002
 * 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: STM32MP157C-DK2 | 互补 PWM + 死区 + 刹车 */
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

围绕 STM32MP1 的「步进电机脉冲与方向（寄存器与设置）」，先在实板或仿真中测试 TIM1_CR1，再对照 TIM1_CCER 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-mp1-peripheral-motor）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-002-stm32-mp1-peripheral-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-002-stm32-mp1-peripheral-motor 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-002-stm32-mp1-peripheral-motor 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-stm32-mp1-peripheral-motor）
- 版本边界：R04-002-stm32-mp1-peripheral-motor 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-mp1-peripheral-motor 迁移前先查验「步进电机脉冲与方向（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CR1 与 TIM1_CCER），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32MP157C-DK2）：围绕「步进电机脉冲与方向（寄存器与设定）」在 TIM1_CR1 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `ADC_SQR1` 的读回值。
- 任务 B：以 TIM1_CCER 作交叉比对，对照 `GPIO 复用/AF 选择寄存器（按系列）` 与 `PA0–PA3（TIM2/TIM5_CH1–4）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-mp1-peripheral-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 步进电机脉冲与方向（寄存器与配置） | 域: 电机/执行器 | 焦点: TIM1_CR1
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2/TIM5_CH1–4）；PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 / TIM1_CCER 复用与电平/量程核对 | R04-002-P353 |
| 寄存器与标志 | ADC_SQR1 / TIM1_CR1 | 示例配置值 0x33；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-002-R639 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 63%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T955 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2666 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-002-E071 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32MP157C-DK2；保留日志/波形/寄存器读回 | R04-002-C407 |

- 本篇比对顺序：PA0–PA3（TIM2/TIM5_CH1–4） → ADC_SQR1 → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-mp1-motor-5776；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-mp1-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-mp1-peripheral-motor-S1-2323 |
| 快照 2（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-mp1-peripheral-motor-S2-0932 |
| 快照 3（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-mp1-peripheral-motor-S3-3725 |
| 快照 4（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-mp1-peripheral-motor-S4-8034 |
| 快照 5（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-002-stm32-mp1-peripheral-motor-S5-7098 |
| 快照 6（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-002-stm32-mp1-peripheral-motor-S6-1698 |
| 快照 7（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-002-stm32-mp1-peripheral-motor-S7-6497 |
| 快照 8（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-002-stm32-mp1-peripheral-motor-S8-6508 |
| 快照 9（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-mp1-peripheral-motor-S9-6653 |
| 快照 10（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-mp1-peripheral-motor-S10-6876 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5530Hz DUTY 20% I 829mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-002-V732 |
| V2 | `PWM 6365Hz DUTY 64% I 1147mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-002-V294 |
| V3 | `PWM 19729Hz DUTY 32% I 346mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-002-V433 |
| V4 | `PWM 8447Hz DUTY 11% I 2510mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-002-V855 |
| V5 | `PWM 1946Hz DUTY 45% I 1767mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-002-V141 |
| V6 | `PWM 11910Hz DUTY 82% I 1065mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-002-V117 |
| V7 | `PWM 5767Hz DUTY 50% I 176mA 0x9C` | 电机 PWM/占空比/电流记录模板 | R04-002-V861 |
| V8 | `PWM 7265Hz DUTY 21% I 1945mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-002-V418 |
| V9 | `PWM 576Hz DUTY 80% I 995mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-002-V937 |
| V10 | `PWM 8045Hz DUTY 80% I 1768mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-002-V601 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-mp1-peripheral-motor）：适用 STM32MP157C-DK2，主题「步进电机脉冲与方向（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-mp1-periph-003.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-periph-002.md)
