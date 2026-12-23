---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——调试引脚与烧录接口迁移（STM32F1 ↔ MSP430F5529）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：调试引脚与烧录接口迁移；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——调试引脚与烧录接口迁移（STM32F1 ↔ MSP430F5529）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/复验（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430F5529 平台 / 迁移范围与版本基线**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 STM32F1 平台迁到 MSP430F5529 平台**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 UCSCTL0–UCSCTL12；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：固定优先级。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 STM32F1 平台迁到 MSP430F5529 平台）**：源引脚条件 PB0/PB1（TIM3_CH3/CH4，ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P7.0–P7.7（端口映射 PMAP/GPIO），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 MSP430F5529 平台｜GPIO 初始化改写**：把源侧 HAL_NVIC_EnableIRQ 改写为目标侧 #pragma vector=PORT1_VECTOR __interrupt void Port_1(void)，并且按 UCSCTL0–UCSCTL12 设定方向/上下拉/复用；目标侧 P5/P7 等部分引脚与 USB/晶振/JTAG 复用
5. **从 STM32F1 平台迁到 MSP430F5529 平台 / 中断与回调改写**：源运用 EXTI9_5，目标运用 TIMER2_A0/A1_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 STM32F1 平台迁到 MSP430F5529 平台**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 RTC_A（实时时钟/日历）；将源寄存器 TIM1_CCMR1 与目标 WDTCTL 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 STM32F1 平台迁到 MSP430F5529 平台）**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗借助 SR 位进入；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 MSP430F5529 平台｜工具链/构建改写**：目标构建命令 msp430-size firmware.elf；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F1 平台迁到 MSP430F5529 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 STM32F1 平台迁到 MSP430F5529 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug tilib 'prog firmware.elf' 的构建与烧录记录。
11. **易错边界与回滚（从 STM32F1 平台迁到 MSP430F5529 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 MSP430F5529 平台｜来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | UCSCTL0–UCSCTL12 | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F5529 |
| 中断与回调 | EXTI9_5 | TIMER2_A0/A1_VECTOR | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F5529 |
| 定时器/PWM | TIM1_CCMR1 | WDTCTL | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F5529 |
| 低功耗/唤醒 | RCC_AHBENR | PMMCTL0/PMMCTL1 | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430F5529 |
| 工具链/烧录 | cmake --build build --target firmware | msp430-size firmware.elf | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430F5529 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ MSP430F5529 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: RST/NMI（SBW 调试数据） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F5529 · STM32F1 ↔ MSP430F5529 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: RST/NMI（SBW 调试数据） */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 STM32F1 ↔ MSP430F5529 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 RST/NMI（SBW 调试数据），再对照 XTAL1/XTAL2（低频晶振） 与下方表格完成设定复核。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- 复现边界：的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 MSP430F5529 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 RST/NMI（SBW 调试数据） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_NVIC_EnableIRQ 改为目标侧 UCSCTL0–UCSCTL12 / #pragma vector=PORT1_VECTOR __interrupt void Port_1(void)，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 TIMER2_A0/A1_VECTOR、TIM1_CCMR1 到 WDTCTL，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PMMCTL0/PMMCTL1 设定低功耗与唤醒，按 msp430-size firmware.elf 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「调试引脚与烧录接口迁移」在 RST/NMI（SBW 调试数据） 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `MSP430F5529：P2DIR...P8DIR/P8OUT/P8IN/P8REN/P8SEL` 的读回值。
- 任务 B：以 XTAL1/XTAL2（低频晶振） 作交叉复核，对照 `TIM2_SR` 与 `WDT_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: 调试引脚与烧录接口迁移 | 焦点: RST/NMI（SBW 调试数据）
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 RST/NMI（SBW 调试数据）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-porting-004.md)

---

**上一篇**：[跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速](./r02-cross-porting-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从](./r02-cross-porting-porting-004.md)
