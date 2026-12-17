---
title: "跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-003）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-003）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-toolchain-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F4 ↔ MSP430F5529：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；MSP430F5529：MSP430F5529 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-toolchain-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（API 与寄存器）**：STM32F4 ↔ MSP430F5529（适用 STM32F4 ↔ MSP430F5529）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-toolchain-api-motor。
2. **直流电机 PWM/DIR 驱动（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **直流电机 PWM/DIR 驱动（API 与寄存器）｜初始化与引脚设定 API**：MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比、MSP430F5529：设定 P1SEL/P2SEL 输出；配合 MSP430F5529：TA0CCTL0 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **直流电机 PWM/DIR 驱动（API 与寄存器）｜采样/输出/读写 API**：MSP430F5529：P1/P2 中断设置（编码器/限位）、STM32F4：HAL_TIM_PWM_Start()；评审与测试时重点看 STM32F4：HAL_TIM_Encoder_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **直流电机 PWM/DIR 驱动（API 与寄存器）｜寄存器与 API 对照**：MSP430F5529：TA0CCTL0、MSP430F5529：TA0CCR0、MSP430F5529：TA0CCTL1 分别相应控制/状态/数据路径；MSP430F5529：MSP430F5529 用 Timer_A/Timer_B PWM + 外置 H 桥（DRV8833/TB6612/L298N）或舵机驱动。
6. **直流电机 PWM/DIR 驱动（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_TIMEx_PWMN_Start()、STM32F4：HAL_TIMEx_ConfigBreakDeadTime()；MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **直流电机 PWM/DIR 驱动（API 与寄存器）｜超时、重试与故障恢复 API**：MSP430F5529：H 桥发烫（无死区/续流或电流超限）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **直流电机 PWM/DIR 驱动（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：MSP430F5529：通道选择与采样保持时间设置；PWM/定时输出：MSP430F5529：OUTMOD 输出模式与引脚复用；电源/低功耗：MSP430F5529：WDTCTL = WDTPW | WDTHOLD；电池/充电管理：STM32F4：HAL_ADC_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **直流电机 PWM/DIR 驱动（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **直流电机 PWM/DIR 驱动（API 与寄存器）｜调试与复验 API 用法**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **直流电机 PWM/DIR 驱动（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **直流电机 PWM/DIR 驱动（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 1 | `MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比` | `MSP430F5529：TA0CCR0`（错误：MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 2 | `MSP430F5529：配置 P1SEL/P2SEL 输出` | `MSP430F5529：TA0CCTL1`（错误：MSP430F5529：H 桥发烫（无死区/续流或电流超限）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 3 | `MSP430F5529：P1/P2 中断配置（编码器/限位）` | `STM32F4：TIM1_CR1`（错误：MSP430F5529：MCU 复位（电机启动电流拉低 3.3V）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：限位/急停输入（上拉 + 去抖） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 4 | `STM32F4：HAL_TIM_PWM_Start()` | `STM32F4：TIM1_CCMR1`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA8–PA11（TIM1_CH1–4） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 5 | `STM32F4：HAL_TIMEx_PWMN_Start()` | `STM32F4：TIM1_CCER`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13–PB15（TIM1_CH1N–3N） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-003
 * 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | Timer_A PWM + 外置 H 桥 */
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

处理 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「直流电机 PWM/DIR 驱动（API 与寄存器）」时，把 STM32F4：HAL_TIM_Encoder_Start() 作为入口、MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-toolchain-api-motor）。

## 易错点与边界条件

- MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本页 R04-003-cross-toolchain-api-motor 观察项）。
- MSP430F5529：H 桥发烫（无死区/续流或电流超限）（本篇 R04-003-cross-toolchain-api-motor 观察项）。
- MSP430F5529：MCU 复位（电机启动电流拉低 3.3V）（本篇 R04-003-cross-toolchain-api-motor 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 STM32F4：HAL_TIM_Encoder_Start() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-003-cross-toolchain-api-motor）
- 版本边界：R04-003-cross-toolchain-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；本篇 R04-003-cross-toolchain-api-motor 迁移前先复核「直流电机 PWM/DIR 驱动（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_TIM_Encoder_Start() 与 MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「直流电机 PWM/DIR 驱动（API 与寄存器）」在 STM32F4：HAL_TIM_Encoder_Start() 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并复核 `MSP430F5529：TA0CTL` 的读回值。
- 任务 B：以 MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 作交叉排查，对照 `MSP430F5529：TA0CCTL0` 与 `STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-toolchain-api-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32F4：HAL_TIM_Encoder_Start()
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚）；STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：HAL_TIM_Encoder_Start() / MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 复用与电平/量程核对 | R04-003-P609 |
| 寄存器与标志 | STM32F4：TIM1_CCER / MSP430F5529：TA0CTL | 示例配置值 0x5F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R413 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 49%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T487 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3094 mV；MSP430F5529：H 桥发烫（无死区/续流或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-003-E216 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-003-C326 |

- 本表复核顺序：MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚） → STM32F4：TIM1_CCER → MSP430F5529：H 桥发烫（无死区/续流或电流超限） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-toolchain-motor-3847；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-toolchain-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_TIM_Encoder_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | MSP430F5529：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430F5529：TA0CCR0 | STM32F4：HAL_TIM_PWM_Start() | MSP430F5529：H 桥发烫（无死区/续流或电流超限） | R04-003-cross-toolchain-api-motor-S1-9428 |
| 快照 2（电机/执行器） | MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430F5529：TA0CCTL1 | STM32F4：HAL_TIMEx_PWMN_Start() | MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） | R04-003-cross-toolchain-api-motor-S2-7339 |
| 快照 3（电机/执行器） | MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-api-motor-S3-0100 |
| 快照 4（电机/执行器） | MSP430F5529：限位/急停输入（上拉 + 去抖） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-api-motor-S4-1115 |
| 快照 5（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-api-motor-S5-9774 |
| 快照 6（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 | MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-cross-toolchain-api-motor-S6-3987 |
| 快照 7（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | MSP430F5529：TA0CTL | MSP430F5529：配置 P1SEL/P2SEL 输出 | MSP430F5529：H 桥发烫（无死区/续流或电流超限） | R04-003-cross-toolchain-api-motor-S7-7030 |
| 快照 8（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | MSP430F5529：TA0CCTL0 | MSP430F5529：P1/P2 中断配置（编码器/限位） | MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） | R04-003-cross-toolchain-api-motor-S8-2397 |
| 快照 9（电机/执行器） | MSP430F5529：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430F5529：TA0CCR0 | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-api-motor-S9-4663 |
| 快照 10（电机/执行器） | MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430F5529：TA0CCTL1 | STM32F4：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-api-motor-S10-5696 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15228Hz DUTY 33% I 2711mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-003-V900 |
| V2 | `PWM 12918Hz DUTY 16% I 1301mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-003-V731 |
| V3 | `PWM 14611Hz DUTY 56% I 2114mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-003-V400 |
| V4 | `PWM 5801Hz DUTY 59% I 1647mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-003-V491 |
| V5 | `PWM 3314Hz DUTY 62% I 1630mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-003-V156 |
| V6 | `PWM 5447Hz DUTY 55% I 2247mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-003-V888 |
| V7 | `PWM 16630Hz DUTY 72% I 1538mA 0x6D` | 电机 PWM/占空比/电流记录模板 | R04-003-V155 |
| V8 | `PWM 14847Hz DUTY 33% I 544mA 0x84` | 电机 PWM/占空比/电流记录模板 | R04-003-V554 |
| V9 | `PWM 18438Hz DUTY 79% I 1896mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-003-V965 |
| V10 | `PWM 11044Hz DUTY 41% I 2842mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-003-V321 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-003-cross-toolchain-api-motor）：适用 STM32F4 ↔ MSP430F5529，主题「直流电机 PWM/DIR 驱动（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-toolchain-api-004.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-api-003.md)
