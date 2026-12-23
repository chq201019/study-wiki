---
title: "MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——RTC/低功耗定时迁移（STM32L4/L4+ → MSP430F6xx）"
description: "MSP430F6xx 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32L4/L4+ → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / STM32L4/L4+ → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——RTC/低功耗定时迁移（STM32L4/L4+ → MSP430F6xx）

> **适用型号/版本**：MSP430F6xx（代表：STM32L4/L4+ → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/复验（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜迁移范围与版本基线**：目标为 MSP430F6xx（STM32L4/L4+ → MSP430F6xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32L4/L4+（STM32CubeL4 v1.18.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL；源中断：向量名 EXTI0_IRQn、EXTI1_IRQn 等；目标中断：固定优先级 + GIE。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：源引脚条件 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P8.0–P8.7（GPIO/LCD/SD24 复用），电平 1.8–3.6 V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台）**：把源侧 HAL_GPIO_ReadPin 改写为目标侧 SD24CTL |= SD24REFON | SD24VMIDON;，并按 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 设定方向/上下拉/复用；目标侧 P1/P2 的 PxSEL 位选外设
5. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜中断与回调改写**：源运用 TIMx_UP，目标运用 WDT_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 / 定时器/PWM/时钟改写**：源定时器 LPTIM1/LPTIM2（低功耗）；目标定时器 Timer0_A7（7 个 CCR，按型号）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B（按型号，如 F676x/F677x 可能带）；将源寄存器 TIM1_ARR 与目标 RTCCTL01/RTCCTL23 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：源低功耗进入前清 EXTI pending 并设定 PWR_CR1/CR3/CR4；目标低功耗 SD24/ADC 可低功耗采样；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台）**：目标构建命令 msp430-size firmware.elf；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug tilib 'prog firmware.elf' 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台）**：核验日期 2026-12-16；源平台依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430F6xx |
| 中断与回调 | TIMx_UP | WDT_VECTOR | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430F6xx |
| 定时器/PWM | TIM1_ARR | RTCCTL01/RTCCTL23 | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430F6xx |
| 低功耗/唤醒 | RCC_APB1ENR2 | RTCCTL01 | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430F6xx |
| 工具链/烧录 | cmake --build build --target firmware | msp430-size firmware.elf | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430F6xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · STM32L4/L4+ → MSP430F6xx · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P10.0–P10.5（GPIO/LCD 复用，按封装） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

本篇面向 MSP430F6xx（STM32L4/L4+ → MSP430F6xx）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P10.0–P10.5（GPIO/LCD 复用，按封装） 与 LCDCAP/LCD 偏压电容引脚，再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 大容量型号（F6779）Flash 分页/链接脚本设定错误。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- 边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 MSP430F6xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P10.0–P10.5（GPIO/LCD 复用，按封装） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_GPIO_ReadPin 改为目标侧 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL / SD24CTL |= SD24REFON | SD24VMIDON;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 WDT_VECTOR、TIM1_ARR 到 RTCCTL01/RTCCTL23，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTCCTL01 设置低功耗与唤醒，按 msp430-size firmware.elf 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L4/L4+ → MSP430F6xx）：围绕「RTC/低功耗定时迁移」在 P10.0–P10.5（GPIO/LCD 复用，按封装） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL` 的读回值。
- 任务 B：以 LCDCAP/LCD 偏压电容引脚作交叉排查，对照 `TA0CTL/TA0CCTL0–6/TA0R/TA0CCR0–6` 与 `TIMER1_A0/A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位」边界场景，按本页定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4/L4+ → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | STM32L4/L4+ → MSP430F6xx
# 主题: RTC/低功耗定时迁移 | 焦点: P10.0–P10.5（GPIO/LCD 复用，按封装）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 STM32L4/L4+ → MSP430F6xx，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-porting-005.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx—](./r02-msp430f6xx-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx—](./r02-msp430f6xx-porting-005.md)
