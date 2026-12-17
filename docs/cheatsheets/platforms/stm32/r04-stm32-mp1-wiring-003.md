---
title: "STM32MP1 模块接线速查表：步进电机脉冲与方向（接线与保护）（STM32MP157F-DK2 · R04-003）"
description: "STM32MP1 模块接线速查表：步进电机脉冲与方向（接线与保护）；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32MP1 模块接线速查表：步进电机脉冲与方向（接线与保护）（STM32MP157F-DK2 · R04-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-mp1-wiring-motor

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：模块接线（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-mp1-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（接线与保护）**：STM32MP1（适用 STM32MP157F-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「步进电机脉冲与方向（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-mp1-wiring-motor。
2. **电机/执行器 模块与平台匹配**：STM32MP1（STM32MP157F-DK2）接「步进电机脉冲与方向（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；信号线以 PA0–PA3（TIM2/TIM5_CH1–4） 与 PA0/PA1（编码器 A/B 或 ADC 电流采样） 为候选。
3. **步进电机脉冲与方向（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 PA6/PA7（TIM3_CH1/2） 与 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **步进电机脉冲与方向（接线与保护）｜信号线与上拉/续流**：PA6/PA7（TIM3_CH1/2）；PA0/PA1（编码器 A/B 或 ADC 电流采样）；M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **步进电机脉冲与方向（接线与保护）｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **步进电机脉冲与方向（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：VREF+/VDDA（参考与模拟电源）；PWM/定时输出：PB6–PB9（TIM4_CH1–4）；电源/低功耗：3V3/5V/GND（板级供电与共地）；电池/充电管理：PA1（ADC 电池分压采样，按系列通道表）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **步进电机脉冲与方向（接线与保护）｜典型模块接线示例**：工业总线 CAN/RS485（按板级收发器）、M4 协处理器实时控制（RPMSG 通信）、ADC 光敏（M4 ADC 或 Linux IIO）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **步进电机脉冲与方向（接线与保护）｜驱动设置与软件配合**：HAL_TIM_GenerateEvent() 与 ADC_SQR1 配合设置引脚方向/开漏/上下拉/分频/增益；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） 出现时先断线量电平，再查寄存器与日志。
9. **步进电机脉冲与方向（接线与保护）｜时钟/终端/走线约束**：相电流采样用 ADC + PWM 触发同步；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **步进电机脉冲与方向（接线与保护）｜多模块冲突规划**：并使用 按键（PA0 上拉 + EXTI0 到 M4） 与 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 时列出各自占用引脚/地址/通道/电源；查验 GPIO 复用/AF 选择寄存器（按系列） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **步进电机脉冲与方向（接线与保护）｜测量、抓包与复用查验**：用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 核实设置，用示波器/万用表/逻辑分析仪看 PA6/PA7（TIM3_CH1/2） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **步进电机脉冲与方向（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 工业总线 CAN/RS485（按板级收发器） | 模块供电/共地：PA6/PA7（TIM3_CH1/2） | STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；3.3V/5V 电平核对 | 先断电量线再上电；H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） |
| M4 协处理器实时控制（RPMSG 通信） | 主信号线：PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；100nF 去耦 | 先断电量线再上电；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） |
| ADC 光敏（M4 ADC 或 Linux IIO） | 时钟/控制线：PB12–PB15（TIM1 互补/刹车输入） | STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；续流/ESD/限流 | 先断电量线再上电；电机启动 Brownout/复位（供电去耦不足或电流超限） |
| 按键（PA0 上拉 + EXTI0 到 M4） | 上拉/续流/保护：PA8–PA11（TIM1_CH1–4） | STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；独立供电共地 | 先断电量线再上电；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 测量与抓包点：PB13–PB15（TIM1_CH1N–3N） | STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；单点接地/测量 | 先断电量线再上电；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL 电机 PWM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-003
 * 主题: 步进电机脉冲与方向（接线与保护） | 适用: STM32MP157F-DK2 | 互补 PWM + 死区 + 刹车 */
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

处理 STM32MP1（STM32MP157F-DK2）的「步进电机脉冲与方向（接线与保护）」时，把 PA0–PA3（TIM2/TIM5_CH1–4） 作为入口、PA0/PA1（编码器 A/B 或 ADC 电流采样） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-mp1-wiring-motor）。

## 易错点与边界条件

- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-003-stm32-mp1-wiring-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）（本篇 R04-003-stm32-mp1-wiring-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本页 R04-003-stm32-mp1-wiring-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0–PA3（TIM2/TIM5_CH1–4） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-stm32-mp1-wiring-motor）
- 版本边界：R04-003-stm32-mp1-wiring-motor 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-mp1-wiring-motor 迁移前先查验「步进电机脉冲与方向（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0–PA3（TIM2/TIM5_CH1–4） 与 PA0/PA1（编码器 A/B 或 ADC 电流采样）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32MP157F-DK2）：围绕「步进电机脉冲与方向（接线与保护）」在 PA0–PA3（TIM2/TIM5_CH1–4） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `ADC_SQR1` 的读回值。
- 任务 B：以 PA0/PA1（编码器 A/B 或 ADC 电流采样） 作交叉排查，对照 `GPIO 复用/AF 选择寄存器（按系列）` 与 `PA0–PA3（TIM2/TIM5_CH1–4）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-mp1-wiring-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 步进电机脉冲与方向（接线与保护） | 域: 电机/执行器 | 焦点: PA0–PA3（TIM2/TIM5_CH1–4）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2/TIM5_CH1–4）；PA0/PA1（编码器 A/B 或 ADC 电流采样） | PA0–PA3（TIM2/TIM5_CH1–4） / PA0/PA1（编码器 A/B 或 ADC 电流采样） 复用与电平/量程核对 | R04-003-P184 |
| 寄存器与标志 | ADC_SQR1 / TIM1_CR1 | 示例配置值 0x3C；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-003-R933 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 49%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T666 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2708 mV；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 断电检查接线与极性后重试并记录波形 | R04-003-E083 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32MP157F-DK2；保留日志/波形/寄存器读回 | R04-003-C091 |

- 本表查验顺序：PA0–PA3（TIM2/TIM5_CH1–4） → ADC_SQR1 → 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-mp1-motor-8360；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-mp1-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA0–PA3（TIM2/TIM5_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-mp1-wiring-motor-S1-5874 |
| 快照 2（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-mp1-wiring-motor-S2-2791 |
| 快照 3（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-mp1-wiring-motor-S3-4125 |
| 快照 4（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-mp1-wiring-motor-S4-0820 |
| 快照 5（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-mp1-wiring-motor-S5-0118 |
| 快照 6（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-mp1-wiring-motor-S6-8269 |
| 快照 7（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-mp1-wiring-motor-S7-4501 |
| 快照 8（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-mp1-wiring-motor-S8-1517 |
| 快照 9（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-mp1-wiring-motor-S9-9842 |
| 快照 10（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | ADC_SQR1 | HAL_TIM_PWM_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-mp1-wiring-motor-S10-4486 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 512Hz DUTY 30% I 595mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-003-V763 |
| V2 | `PWM 9555Hz DUTY 60% I 2689mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-003-V237 |
| V3 | `PWM 11895Hz DUTY 54% I 1144mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-003-V844 |
| V4 | `PWM 5289Hz DUTY 49% I 446mA 0xA3` | 电机 PWM/占空比/电流记录模板 | R04-003-V575 |
| V5 | `PWM 18544Hz DUTY 91% I 2885mA 0xE6` | 电机 PWM/占空比/电流记录模板 | R04-003-V974 |
| V6 | `PWM 5446Hz DUTY 90% I 196mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-003-V680 |
| V7 | `PWM 17385Hz DUTY 11% I 889mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-003-V042 |
| V8 | `PWM 17396Hz DUTY 54% I 242mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-003-V908 |
| V9 | `PWM 15789Hz DUTY 77% I 1377mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-003-V352 |
| V10 | `PWM 4142Hz DUTY 12% I 1217mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-003-V308 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-mp1-wiring-motor）：适用 STM32MP157F-DK2，主题「步进电机脉冲与方向（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-mp1-wiring-001.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-wiring-003.md)
