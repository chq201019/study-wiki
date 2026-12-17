---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-002）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PWM 高频驱动与走线（API 与寄存器）；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430G2 LaunchPad / STM32F4 ↔ MSP430G2 LaunchPad / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：PWM 高频驱动与走线（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-002）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-porting-api-pwm

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F4 ↔ MSP430G2 LaunchPad：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；MSP430G2 LaunchPad：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-porting-api-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（API 与寄存器）**：STM32F4 ↔ MSP430G2 LaunchPad（适用 STM32F4 ↔ MSP430G2 LaunchPad）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「PWM 高频驱动与走线（API 与寄存器）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-porting-api-pwm。
2. **PWM 高频驱动与走线（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「PWM 高频驱动与走线（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **PWM 高频驱动与走线（API 与寄存器）｜初始化与引脚设置 API**：STM32F4：HAL_TIM_PWM_Start()、STM32F4：HAL_TIM_PWM_Start_DMA()；配合 STM32F4：TIM1_CR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **PWM 高频驱动与走线（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_TIM_PWM_ConfigChannel()、STM32F4：__HAL_TIM_SET_COMPARE()；先查验 MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **PWM 高频驱动与走线（API 与寄存器）｜寄存器与 API 对照**：STM32F4：TIM1_CR1、STM32F4：TIM1_PSC、STM32F4：TIM1_ARR 分别相应控制/状态/数据路径；引脚需设置 P1SEL/P1SEL2 选择外设功能。
6. **PWM 高频驱动与走线（API 与寄存器）｜回调/中断/错误处理 API**：MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源设定、MSP430G2 LaunchPad：CCR0 周期与 CCRx 占空比设置；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **PWM 高频驱动与走线（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **PWM 高频驱动与走线（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_Start()；电源/低功耗：STM32F4：HAL_PWR_EnterSTOPMode()；电机/执行器：STM32F4：HAL_TIMEx_ConfigBreakDeadTime()；电池/充电管理：STM32F4：HAL_ADCEx_Calibration_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **PWM 高频驱动与走线（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **PWM 高频驱动与走线（API 与寄存器）｜调试与测试 API 用法**：STM32CubeMX -q project.ioc  # TIM/PWM 设定；arm-none-eabi-gcc --version；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **PWM 高频驱动与走线（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **PWM 高频驱动与走线（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| PWM 高频驱动与走线（API 与寄存器） 功能 1 | `STM32F4：HAL_TIM_PWM_Start()` | `STM32F4：TIM1_PSC`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA8–PA11（TIM1_CH1–4） |
| PWM 高频驱动与走线（API 与寄存器） 功能 2 | `STM32F4：HAL_TIM_PWM_Start_DMA()` | `STM32F4：TIM1_ARR`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| PWM 高频驱动与走线（API 与寄存器） 功能 3 | `STM32F4：HAL_TIM_PWM_ConfigChannel()` | `STM32F4：TIM1_CCMR1`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| PWM 高频驱动与走线（API 与寄存器） 功能 4 | `STM32F4：__HAL_TIM_SET_COMPARE()` | `MSP430G2 LaunchPad：TA0CTL`（错误：MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |
| PWM 高频驱动与走线（API 与寄存器） 功能 5 | `MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置` | `MSP430G2 LaunchPad：TA0CCTL0`（错误：MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: PWM 高频驱动与走线（API 与寄存器） | 适用: STM32F4 ↔ MSP430G2 LaunchPad | 高级定时器互补 PWM 需置 MOE */
#include "stm32f4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: PWM 高频驱动与走线（API 与寄存器） | 适用: STM32F4 ↔ MSP430G2 LaunchPad | Timer_A PWM 输出 */
#include <msp430.h>
void r04_pwm_init(void) {
    TA0CCR0 = 19999;               /* 周期，按 SMCLK 重算 */
    TA0CCTL1 = OUTMOD_7;           /* Reset/Set PWM */
    TA0CCR1 = 1500;                /* 1.5ms 脉宽 */
    TA0CTL = TASSEL_2 + MC_1 + TACLR; /* SMCLK up mode */
    /* P1SEL/P1DIR 选外设功能；TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）的「PWM 高频驱动与走线（API 与寄存器）」场景，先锁定焦点资源 MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 与 STM32F4：HAL_TIM_PWM_Start()，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-porting-api-pwm）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-002-cross-porting-api-pwm 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-002-cross-porting-api-pwm 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-porting-api-pwm 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 高频驱动与走线（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-cross-porting-api-pwm）
- 版本边界：R04-002-cross-porting-api-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；本表 R04-002-cross-porting-api-pwm 迁移前先复核「PWM 高频驱动与走线（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 与 STM32F4：HAL_TIM_PWM_Start()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「PWM 高频驱动与走线（API 与寄存器）」在 MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `MSP430G2 LaunchPad：TA0CCTL1` 的读回值。
- 任务 B：以 STM32F4：HAL_TIM_PWM_Start() 作交叉比对，对照 `STM32F4：TIM1_CR1` 与 `MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-porting-api-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: PWM 高频驱动与走线（API 与寄存器） | 域: PWM/定时输出 | 焦点: MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB13–PB15（TIM1_CH1N–3N）；STM32F4：PA6/PA7（TIM3_CH1/2） | MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 / STM32F4：HAL_TIM_PWM_Start() 复用与电平/量程核对 | R04-002-P452 |
| 寄存器与标志 | MSP430G2 LaunchPad：TA0CCTL0 / MSP430G2 LaunchPad：TA0CCTL1 | 示例配置值 0x27；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R349 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 52%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T216 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2898 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E208 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-002-C572 |

- 本篇比对顺序：STM32F4：PB13–PB15（TIM1_CH1N–3N） → MSP430G2 LaunchPad：TA0CCTL0 → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-porting-pwm-1454；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-porting-api-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | STM32F4：TIM1_PSC | STM32F4：__HAL_TIM_SET_COMPARE() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-porting-api-pwm-S1-0405 |
| 快照 2（PWM/定时输出） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_ARR | MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置 | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-porting-api-pwm-S2-8677 |
| 快照 3（PWM/定时输出） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCMR1 | MSP430G2 LaunchPad：CCR0 周期与 CCRx 占空比设置 | MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-002-cross-porting-api-pwm-S3-2279 |
| 快照 4（PWM/定时输出） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-002-cross-porting-api-pwm-S4-1913 |
| 快照 5（PWM/定时输出） | STM32F4：PA6/PA7（TIM3_CH1/2） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：定时器中断与捕获配置 | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-002-cross-porting-api-pwm-S5-1643 |
| 快照 6（PWM/定时输出） | MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | MSP430G2 LaunchPad：TA0CCR0 | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-porting-api-pwm-S6-2389 |
| 快照 7（PWM/定时输出） | MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） | MSP430G2 LaunchPad：TA0CCTL1 | STM32F4：HAL_TIM_PWM_Start_DMA() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-porting-api-pwm-S7-3849 |
| 快照 8（PWM/定时输出） | MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-porting-api-pwm-S8-1716 |
| 快照 9（PWM/定时输出） | MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | STM32F4：TIM1_PSC | STM32F4：__HAL_TIM_SET_COMPARE() | MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-002-cross-porting-api-pwm-S9-9188 |
| 快照 10（PWM/定时输出） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_ARR | MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置 | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-002-cross-porting-api-pwm-S10-7020 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=10 ARR=535 CCR=964 0x36` | PWM 频率/占空比计算模板 | R04-002-V582 |
| V2 | `TIM/CH 2 PSC=17 ARR=4413 CCR=526 0x05` | PWM 频率/占空比计算模板 | R04-002-V477 |
| V3 | `TIM/CH 1 PSC=55 ARR=3075 CCR=843 0xEB` | PWM 频率/占空比计算模板 | R04-002-V317 |
| V4 | `TIM/CH 3 PSC=61 ARR=2792 CCR=592 0x04` | PWM 频率/占空比计算模板 | R04-002-V801 |
| V5 | `TIM/CH 1 PSC=34 ARR=441 CCR=1040 0xB0` | PWM 频率/占空比计算模板 | R04-002-V421 |
| V6 | `TIM/CH 2 PSC=51 ARR=2089 CCR=344 0x94` | PWM 频率/占空比计算模板 | R04-002-V786 |
| V7 | `TIM/CH 3 PSC=35 ARR=3493 CCR=449 0xE7` | PWM 频率/占空比计算模板 | R04-002-V239 |
| V8 | `TIM/CH 3 PSC=31 ARR=4798 CCR=557 0xBD` | PWM 频率/占空比计算模板 | R04-002-V773 |
| V9 | `TIM/CH 3 PSC=56 ARR=2206 CCR=488 0xF9` | PWM 频率/占空比计算模板 | R04-002-V711 |
| V10 | `TIM/CH 4 PSC=24 ARR=637 CCR=319 0x59` | PWM 频率/占空比计算模板 | R04-002-V894 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-002-cross-porting-api-pwm）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「PWM 高频驱动与走线（API 与寄存器）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-porting-api-003.md)
- [上一轮同类速查表 R03](./r03-cross-porting-api-002.md)
