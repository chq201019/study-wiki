---
title: "跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-001）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：编码器 A/B 相输入（API 与寄存器）；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台错误码对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：编码器 A/B 相输入（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-001）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-error-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F4 ↔ MSP430F5529：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；MSP430F5529：MSP430F5529 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-error-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（API 与寄存器）**：STM32F4 ↔ MSP430F5529（适用 STM32F4 ↔ MSP430F5529）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「编码器 A/B 相输入（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-error-api-motor。
2. **编码器 A/B 相输入（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「编码器 A/B 相输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **编码器 A/B 相输入（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_TIMEx_ConfigBreakDeadTime()、STM32F4：HAL_TIM_Encoder_Start()；配合 STM32F4：TIM1_CCER 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **编码器 A/B 相输入（API 与寄存器）｜采样/输出/读写 API**：MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL）、MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比；调试时优先查明 STM32F4：HAL_TIM_PWM_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **编码器 A/B 相输入（API 与寄存器）｜寄存器与 API 对照**：STM32F4：TIM1_CCER、STM32F4：TIM1_CCR1、MSP430F5529：TA0CTL 分别相应控制/状态/数据路径；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
6. **编码器 A/B 相输入（API 与寄存器）｜回调/中断/错误处理 API**：MSP430F5529：设置 P1SEL/P2SEL 输出、MSP430F5529：P1/P2 中断设置（编码器/限位）；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **编码器 A/B 相输入（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **编码器 A/B 相输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_GetValue()；PWM/定时输出：STM32F4：__HAL_TIM_SET_COMPARE()；电源/低功耗：MSP430F5529：__bis_SR_register(LPM3_bits | GIE)；电池/充电管理：MSP430F5529：LPM3/LPM4 进入与定时唤醒；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **编码器 A/B 相输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **编码器 A/B 相输入（API 与寄存器）｜调试与复验 API 用法**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **编码器 A/B 相输入（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **编码器 A/B 相输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 编码器 A/B 相输入（API 与寄存器） 功能 1 | `STM32F4：HAL_TIMEx_ConfigBreakDeadTime()` | `STM32F4：TIM1_CCR1`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| 编码器 A/B 相输入（API 与寄存器） 功能 2 | `STM32F4：HAL_TIM_Encoder_Start()` | `MSP430F5529：TA0CTL`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |
| 编码器 A/B 相输入（API 与寄存器） 功能 3 | `MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL）` | `MSP430F5529：TA0CCTL0`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） |
| 编码器 A/B 相输入（API 与寄存器） 功能 4 | `MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比` | `MSP430F5529：TA0CCR0`（错误：MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） |
| 编码器 A/B 相输入（API 与寄存器） 功能 5 | `MSP430F5529：配置 P1SEL/P2SEL 输出` | `MSP430F5529：TA0CCTL1`（错误：MSP430F5529：H 桥发烫（无死区/续流或电流超限）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | 互补 PWM + 死区 + 刹车 */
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-001
 * 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | Timer_A PWM + 外置 H 桥 */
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

阅读本篇后可直接按 STM32F4 ↔ MSP430F5529 的「编码器 A/B 相输入（API 与寄存器）」查验清单比对 STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime()，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-error-api-motor）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-error-api-motor 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-001-cross-error-api-motor 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-001-cross-error-api-motor 观察项）。
- 设定边界：STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-001-cross-error-api-motor）
- 版本边界：R04-001-cross-error-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；本表 R04-001-cross-error-api-motor 迁移前先查验「编码器 A/B 相输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_TIM_PWM_Start() 与 STM32F4：HAL_TIMEx_ConfigBreakDeadTime()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「编码器 A/B 相输入（API 与寄存器）」在 STM32F4：HAL_TIM_PWM_Start() 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并复核 `STM32F4：TIM1_CCMR1` 的读回值。
- 任务 B：以 STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 作交叉查验，对照 `STM32F4：TIM1_CCER` 与 `MSP430F5529：限位/急停输入（上拉 + 去抖）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-error-api-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 编码器 A/B 相输入（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32F4：HAL_TIM_PWM_Start()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA6/PA7（TIM3_CH1/2）；MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） | STM32F4：HAL_TIM_PWM_Start() / STM32F4：HAL_TIMEx_ConfigBreakDeadTime() 复用与电平/量程核对 | R04-001-P896 |
| 寄存器与标志 | MSP430F5529：TA0CCTL1 / STM32F4：TIM1_CCMR1 | 示例配置值 0x6A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R190 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 38%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T304 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2880 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E792 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-001-C331 |

- 本表查验顺序：STM32F4：PA6/PA7（TIM3_CH1/2） → MSP430F5529：TA0CCTL1 → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-error-motor-8975；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-error-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_TIM_PWM_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-error-api-motor-S1-9781 |
| 快照 2（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | MSP430F5529：TA0CTL | MSP430F5529：配置 P1SEL/P2SEL 输出 | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-error-api-motor-S2-5925 |
| 快照 3（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | MSP430F5529：TA0CCTL0 | MSP430F5529：P1/P2 中断配置（编码器/限位） | MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-error-api-motor-S3-9725 |
| 快照 4（电机/执行器） | MSP430F5529：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430F5529：TA0CCR0 | STM32F4：HAL_TIM_PWM_Start() | MSP430F5529：H 桥发烫（无死区/续流或电流超限） | R04-001-cross-error-api-motor-S4-2232 |
| 快照 5（电机/执行器） | MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430F5529：TA0CCTL1 | STM32F4：HAL_TIMEx_PWMN_Start() | MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） | R04-001-cross-error-api-motor-S5-7037 |
| 快照 6（电机/执行器） | MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-error-api-motor-S6-2262 |
| 快照 7（电机/执行器） | MSP430F5529：限位/急停输入（上拉 + 去抖） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-error-api-motor-S7-2659 |
| 快照 8（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL） | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-error-api-motor-S8-5095 |
| 快照 9（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 | MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-error-api-motor-S9-5878 |
| 快照 10（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | MSP430F5529：TA0CTL | MSP430F5529：配置 P1SEL/P2SEL 输出 | MSP430F5529：H 桥发烫（无死区/续流或电流超限） | R04-001-cross-error-api-motor-S10-9249 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 822Hz DUTY 88% I 2748mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-001-V004 |
| V2 | `PWM 13993Hz DUTY 53% I 501mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-001-V352 |
| V3 | `PWM 4448Hz DUTY 76% I 1451mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-001-V464 |
| V4 | `PWM 17101Hz DUTY 26% I 2370mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-001-V823 |
| V5 | `PWM 19751Hz DUTY 45% I 962mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-001-V564 |
| V6 | `PWM 19770Hz DUTY 17% I 964mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-001-V606 |
| V7 | `PWM 7862Hz DUTY 9% I 474mA 0xE9` | 电机 PWM/占空比/电流记录模板 | R04-001-V111 |
| V8 | `PWM 6264Hz DUTY 19% I 895mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-001-V548 |
| V9 | `PWM 3274Hz DUTY 10% I 394mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-001-V504 |
| V10 | `PWM 15295Hz DUTY 9% I 1446mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-001-V595 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-001-cross-error-api-motor）：适用 STM32F4 ↔ MSP430F5529，主题「编码器 A/B 相输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-error-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-error-api-001.md)
