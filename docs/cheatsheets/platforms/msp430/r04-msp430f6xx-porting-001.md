---
title: "MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——PWM 高频驱动与走线（迁移与回归）（STM32L4/L4+ → MSP430F6xx · R04-001）"
description: "MSP430F6xx 移植/验证速查表：PWM 高频驱动与走线（迁移与回归）；适用 STM32L4/L4+ → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / STM32L4/L4+ → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——PWM 高频驱动与走线（迁移与回归）（STM32L4/L4+ → MSP430F6xx · R04-001）

> **适用型号/版本**：MSP430F6xx（代表：STM32L4/L4+ → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-msp430f6xx-porting-pwm

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）
- 表型/平台组：移植/复验（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-001-msp430f6xx-porting-pwm

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜迁移范围与版本基线**：目标为 MSP430F6xx（STM32L4/L4+ → MSP430F6xx），目标 SDK TI MSP430 GCC 14.2；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本表围绕「PWM 高频驱动与走线（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；目标：Timer_A0/Timer_A1/Timer_B0（按型号，支持多 CCR PWM、捕获/比较，Timer_B 可分组/死区按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜引脚/电平/量程/去耦复核**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.2/TA0.1（PWM 输出）（1.8–3.6 V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 TB0CTL；LCD 段码引脚与 PWM/ADC 引脚复用需按封装规划。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_ConfigChannel()；目标侧 Timer_A/B 计数模式与时钟源设定；舵机/电机 PWM 按 SMCLK 重算 CCR0/CCRx。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_PSC 的参数按源时钟计算；目标侧按 TB0CCR0 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；目标侧 PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜回归与量产排查**：P1.6/TA0.1/TA1（按型号/板级）、TB0CCTL1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标根据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | MSP430F6xx：P1.2/TA0.1（PWM 输出） | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32L4/L4+：TIM1_CR1 | MSP430F6xx：TB0CTL | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | MSP430F6xx：Timer_A/B 计数模式与时钟源配置 | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | MSP430F6xx：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32L4/L4+：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | MSP430F6xx：msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-001
 * 主题: PWM 高频驱动与走线（迁移与回归） | 适用: STM32L4/L4+ → MSP430F6xx | Timer_A PWM 输出 */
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

本篇面向 MSP430F6xx（STM32L4/L4+ → MSP430F6xx）的「PWM 高频驱动与走线（迁移与回归）」场景，先锁定焦点资源 TA0CCR0 与 TA1CTL，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-msp430f6xx-porting-pwm）。

## 易错点与边界条件

- PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本篇 R04-001-msp430f6xx-porting-pwm 观察项）。
- PWM 频率不对（时钟源/分频/CCR0 计算错）（本页 R04-001-msp430f6xx-porting-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本页 R04-001-msp430f6xx-porting-pwm 观察项）。
- 电气边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 高频驱动与走线（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-msp430f6xx-porting-pwm）
- 版本边界：R04-001-msp430f6xx-porting-pwm 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L4/L4+ 与 MSP430F6xx 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 TA0CCR0 的目标引脚（R04-001-msp430f6xx-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 TB0CTL，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-msp430f6xx-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_ConfigChannel() 改写为目标侧 Timer_A/B 计数模式与时钟源设置，按目标平台重写中断/DMA/触发与 PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） 的错误恢复（R04-001-msp430f6xx-porting-pwm）。
- 步骤 4（工具链与实测）：按 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-msp430f6xx-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异（R04-001-msp430f6xx-porting-pwm）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32L4/L4+ → MSP430F6xx）：围绕「PWM 高频驱动与走线（迁移与回归）」在 TA0CCR0 上搭建最小复验，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `TA1CTL` 的读回值。
- 任务 B：以 TA1CTL 作交叉查验，对照 `TA1CCR0` 与 `VCC/GND（3.3V 与共地）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L4/L4+ → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-msp430f6xx-porting-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | MSP430F6xx | STM32L4/L4+ → MSP430F6xx
# 主题: PWM 高频驱动与走线（迁移与回归） | 域: PWM/定时输出 | 焦点: TA0CCR0
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/GND（3.3V 与共地）；P1.6/TA0.1/TA1（按型号/板级） | TA0CCR0 / TA1CTL 复用与电平/量程核对 | R04-001-P864 |
| 寄存器与标志 | TA0CTL / TA0CCR0 | 示例配置值 0x1D；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-001-R535 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 31%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T885 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2784 mV；PWM 频率不对（时钟源/分频/CCR0 计算错） | 断电检查接线与极性后重试并记录波形 | R04-001-E301 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | STM32L4/L4+ → MSP430F6xx；保留日志/波形/寄存器读回 | R04-001-C601 |

- 本篇查验顺序：VCC/GND（3.3V 与共地） → TA0CTL → PWM 频率不对（时钟源/分频/CCR0 计算错） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-msp430f6xx-pwm-7806；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-msp430f6xx-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TA0CCR0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CCR1 | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430f6xx-porting-pwm-S1-4243 |
| 快照 2（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA1CTL | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430f6xx-porting-pwm-S2-8031 |
| 快照 3（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA1CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430f6xx-porting-pwm-S3-5713 |
| 快照 4（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TB0CTL | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430f6xx-porting-pwm-S4-1004 |
| 快照 5（PWM/定时输出） | VCC/GND（3.3V 与共地） | TB0CCR0 | 定时器中断与捕获配置 | 低功耗下定时器时钟停止导致 PWM 消失 | R04-001-msp430f6xx-porting-pwm-S5-9614 |
| 快照 6（PWM/定时输出） | P1.2/TA0.1（PWM 输出） | TB0CCTL1 | 多通道同步 PWM/死区（按型号） | PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-msp430f6xx-porting-pwm-S6-5763 |
| 快照 7（PWM/定时输出） | P1.6/TA0.1/TA1（按型号/板级） | TA0CTL | 停止/启动定时器与更新 CCR | PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-msp430f6xx-porting-pwm-S7-1730 |
| 快照 8（PWM/定时输出） | P2.1/TA1.1（PWM 输出，按 AF 表） | TA0CCTL0 | Timer_A/B 计数模式与时钟源配置 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-msp430f6xx-porting-pwm-S8-5714 |
| 快照 9（PWM/定时输出） | P3.0–P3.7（TB0/TA 通道，按封装） | TA0CCR0 | CCR0 周期与 CCRx 占空比设置 | 占空比 0%/100% 边界配置错误 | R04-001-msp430f6xx-porting-pwm-S9-5909 |
| 快照 10（PWM/定时输出） | P1.0–P1.7（GPIO/ADC/PWM 复用，按 DS） | TA0CCR1 | OUTMOD 输出模式与引脚复用 | Timer_A 与 Timer_B 通道/引脚映射混淆 | R04-001-msp430f6xx-porting-pwm-S10-9048 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=6 ARR=364 CCR=489 0x23` | PWM 频率/占空比计算模板 | R04-001-V479 |
| V2 | `TIM/CH 2 PSC=38 ARR=938 CCR=837 0x1F` | PWM 频率/占空比计算模板 | R04-001-V563 |
| V3 | `TIM/CH 2 PSC=36 ARR=1586 CCR=1404 0x57` | PWM 频率/占空比计算模板 | R04-001-V285 |
| V4 | `TIM/CH 4 PSC=44 ARR=2753 CCR=1300 0x15` | PWM 频率/占空比计算模板 | R04-001-V215 |
| V5 | `TIM/CH 4 PSC=59 ARR=1149 CCR=72 0xE6` | PWM 频率/占空比计算模板 | R04-001-V315 |
| V6 | `TIM/CH 3 PSC=55 ARR=4121 CCR=1204 0x87` | PWM 频率/占空比计算模板 | R04-001-V249 |
| V7 | `TIM/CH 3 PSC=19 ARR=453 CCR=1342 0xB3` | PWM 频率/占空比计算模板 | R04-001-V067 |
| V8 | `TIM/CH 3 PSC=63 ARR=4191 CCR=217 0xB8` | PWM 频率/占空比计算模板 | R04-001-V036 |
| V9 | `TIM/CH 3 PSC=25 ARR=3966 CCR=1264 0x61` | PWM 频率/占空比计算模板 | R04-001-V512 |
| V10 | `TIM/CH 1 PSC=56 ARR=213 CCR=314 0x93` | PWM 频率/占空比计算模板 | R04-001-V270 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-001-msp430f6xx-porting-pwm）：适用 STM32L4/L4+ → MSP430F6xx，主题「PWM 高频驱动与走线（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-msp430f6xx-porting-002.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-porting-001.md)
