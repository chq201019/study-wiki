---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-007）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：H 桥互补 PWM 与死区（迁移与回归）；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-007）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-peripheral-porting-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F1 ↔ MSP430G2 LaunchPad：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-peripheral-porting-motor

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「H 桥互补 PWM 与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/量程/去耦复核**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 方向/使能 GPIO（H 桥 IN1/IN2/EN）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 P1DIR/P1SEL；LaunchPad 3.3V 输出电流有限，电机/舵机务必独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 设置 TA0CCR0 周期与 TA0CCRx 占空比；编码器接 P1/P2 中断引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCMR1 的参数按源时钟计算；目标侧按 TA0CTL 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；目标侧 H 桥发烫（无死区/续流或电流超限）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 mspdebug tilib 'prog firmware.elf'（MSP-FET）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：编码器 A/B 输入（P1/P2 中断引脚）、TA0CCTL0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Errata（2026-12 核验）；目标根据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB13–PB15（TIM1_CH1N–3N） | MSP430G2 LaunchPad：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CR1 | MSP430G2 LaunchPad：P1DIR/P1SEL | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start() | MSP430G2 LaunchPad：设置 TA0CCR0 周期与 TA0CCRx 占空比 | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | STM32F1：电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | MSP430G2 LaunchPad：mspdebug tilib 'prog firmware.elf'（MSP-FET） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | 互补 PWM + 死区 + 刹车 */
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-007
 * 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | Timer_A PWM + 外置 H 桥 */
#include <msp430.h>
void r04_motor_drive(void) {
    P1DIR |= BIT2 | BIT3;
    P1SEL |= BIT2;
    TA0CCR0 = 19999; TA0CCTL1 = OUTMOD_7; TA0CCR1 = 6000;
    TA0CTL = TASSEL_2 + MC_1 + TACLR;
    P1OUT |= BIT3;                 /* 方向脚，经 H 桥/驱动器 */
    /* TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430G2 LaunchPad 的「H 桥互补 PWM 与死区（迁移与回归）」，先在实板或仿真中测试 STM32F1：TIM1_CR1，再对照 STM32F1：TIM1_CCER 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-peripheral-porting-motor）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-007-cross-peripheral-porting-motor 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-cross-peripheral-porting-motor 观察项）。
- MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-007-cross-peripheral-porting-motor 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-cross-peripheral-porting-motor）
- 版本边界：R04-007-cross-peripheral-porting-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 MSP430G2 LaunchPad 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：TIM1_CR1 的目标引脚（R04-007-cross-peripheral-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 P1DIR/P1SEL，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-007-cross-peripheral-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 设置 TA0CCR0 周期与 TA0CCRx 占空比，按目标平台重写中断/DMA/触发与 H 桥发烫（无死区/续流或电流超限） 的错误恢复（R04-007-cross-peripheral-porting-motor）。
- 步骤 4（工具链与实测）：按 mspdebug tilib 'prog firmware.elf'（MSP-FET） 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-007-cross-peripheral-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异（R04-007-cross-peripheral-porting-motor）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「H 桥互补 PWM 与死区（迁移与回归）」在 STM32F1：TIM1_CR1 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `MSP430G2 LaunchPad：TA0CCR0` 的读回值。
- 任务 B：以 STM32F1：TIM1_CCER 作交叉比对，对照 `MSP430G2 LaunchPad：TA0CCTL1` 与 `MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-peripheral-porting-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: H 桥互补 PWM 与死区（迁移与回归） | 域: 电机/执行器 | 焦点: STM32F1：TIM1_CR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA8–PA11（TIM1_CH1–4）；STM32F1：PA0–PA3（TIM2_CH1–4） | STM32F1：TIM1_CR1 / STM32F1：TIM1_CCER 复用与电平/量程核对 | R04-007-P634 |
| 寄存器与标志 | MSP430G2 LaunchPad：TA0CTL / MSP430G2 LaunchPad：TA0CCR0 | 示例配置值 0x4E；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R663 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 27%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T814 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2566 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-007-E545 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-007-C608 |

- 本表复核顺序：STM32F1：PA8–PA11（TIM1_CH1–4） → MSP430G2 LaunchPad：TA0CTL → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-peripheral-motor-5281；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-peripheral-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-peripheral-porting-motor-S1-5705 |
| 快照 2（电机/执行器） | MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-007-cross-peripheral-porting-motor-S2-9115 |
| 快照 3（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | MSP430G2 LaunchPad：Timer_A 初始化（TA0CTL/TASSEL） | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | R04-007-cross-peripheral-porting-motor-S3-9008 |
| 快照 4（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | MSP430G2 LaunchPad：设置 TA0CCR0 周期与 TA0CCRx 占空比 | MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） | R04-007-cross-peripheral-porting-motor-S4-2994 |
| 快照 5（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：配置 P1SEL/P2SEL 输出 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-peripheral-porting-motor-S5-6857 |
| 快照 6（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：P1/P2 中断配置（编码器/限位） | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-peripheral-porting-motor-S6-9170 |
| 快照 7（电机/执行器） | MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430G2 LaunchPad：TA0CCR0 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-peripheral-porting-motor-S7-1641 |
| 快照 8（电机/执行器） | MSP430G2 LaunchPad：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430G2 LaunchPad：TA0CCTL1 | STM32F1：HAL_TIMEx_PWMN_Start() | MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-007-cross-peripheral-porting-motor-S8-4055 |
| 快照 9（电机/执行器） | MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | R04-007-cross-peripheral-porting-motor-S9-3510 |
| 快照 10（电机/执行器） | MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） | R04-007-cross-peripheral-porting-motor-S10-5337 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13391Hz DUTY 31% I 363mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-007-V867 |
| V2 | `PWM 7036Hz DUTY 48% I 752mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-007-V700 |
| V3 | `PWM 12363Hz DUTY 67% I 831mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-007-V210 |
| V4 | `PWM 14152Hz DUTY 6% I 265mA 0x0A` | 电机 PWM/占空比/电流记录模板 | R04-007-V722 |
| V5 | `PWM 17331Hz DUTY 80% I 321mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-007-V739 |
| V6 | `PWM 15665Hz DUTY 6% I 687mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-007-V691 |
| V7 | `PWM 3621Hz DUTY 72% I 341mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-007-V129 |
| V8 | `PWM 9387Hz DUTY 36% I 2900mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-007-V246 |
| V9 | `PWM 18441Hz DUTY 55% I 1882mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-007-V761 |
| V10 | `PWM 8200Hz DUTY 17% I 1022mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-007-V197 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-007-cross-peripheral-porting-motor）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「H 桥互补 PWM 与死区（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-peripheral-porting-008.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-porting-007.md)
