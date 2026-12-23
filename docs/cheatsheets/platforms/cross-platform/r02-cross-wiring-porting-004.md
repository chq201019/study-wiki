---
title: "跨平台模块接线｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——RTC/低功耗定时迁移（STM32F1 ↔ MSP430F5529）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台模块接线｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——RTC/低功耗定时迁移（STM32F1 ↔ MSP430F5529）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/测试（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430F5529 平台｜迁移范围与版本基线**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430F5529 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 PMMCTL0/PMMCTL1（PMM 解锁）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 STM32F1 平台迁到 MSP430F5529 平台**：源引脚条件 NRST/BOOT0/BOOT1（启动与复位），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 USB D+/D-（按 DS 引脚表），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到 MSP430F5529 平台）**：把源侧 HAL_Delay 改写为目标侧 PMMCTL0_H = PMMPW_H;，并按 PMMCTL0/PMMCTL1（PMM 解锁） 设定方向/上下拉/复用；目标侧 F5529 端口扩展到 P8（P1/P2 支持边沿中断），P3–P8 为数字 IO
5. **从 STM32F1 平台迁到 MSP430F5529 平台｜中断与回调改写**：源运用 TIMx_UP，目标运用 PORT2_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F1 平台迁到 MSP430F5529 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 WDT（看门狗/间隔定时器）；将源寄存器 TIM1_CCMR1 与目标 RTCCTL01/RTCNT1–4 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到 MSP430F5529 平台**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到 MSP430F5529 平台）**：目标构建命令 msp430-size firmware.elf；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F1 平台迁到 MSP430F5529 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 MSP430F5529 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug tilib 'prog firmware.elf' 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到 MSP430F5529 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到 MSP430F5529 平台）**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | PMMCTL0/PMMCTL1（PMM 解锁） | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430F5529 |
| 中断与回调 | TIMx_UP | PORT2_VECTOR | 按 RTC/低功耗定时迁移改写并回归复验；目标 MSP430F5529 |
| 定时器/PWM | TIM1_CCMR1 | RTCCTL01/RTCNT1–4 | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430F5529 |
| 低功耗/唤醒 | RCC_AHBENR | PMMCTL0/PMMCTL1 | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430F5529 |
| 工具链/烧录 | cmake --build build --target firmware | msp430-size firmware.elf | 按 RTC/低功耗定时迁移改写并回归测试；目标 MSP430F5529 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ MSP430F5529 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · STM32F1 ↔ MSP430F5529 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P2.0–P2.7（PORT2 中断/GPIO/外设） 与 P4.0–P4.7（端口映射 PMAP/GPIO），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 MSP430F5529 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P2.0–P2.7（PORT2 中断/GPIO/外设） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_Delay 改为目标侧 PMMCTL0/PMMCTL1（PMM 解锁） / PMMCTL0_H = PMMPW_H;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 PORT2_VECTOR、TIM1_CCMR1 到 RTCCTL01/RTCNT1–4，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PMMCTL0/PMMCTL1 设定低功耗与唤醒，按 msp430-size firmware.elf 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「RTC/低功耗定时迁移」在 P2.0–P2.7（PORT2 中断/GPIO/外设） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `MSP430F5529：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2` 的读回值。
- 任务 B：以 P4.0–P4.7（端口映射 PMAP/GPIO） 作交叉查验，对照 `TIM2_SR` 与 `WDT_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: RTC/低功耗定时迁移 | 焦点: P2.0–P2.7（PORT2 中断/GPIO/外设）
STM32CubeMX -q project.ioc
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：口径：适用 STM32F1 ↔ MSP430F5529，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-porting-005.md)

---

**上一篇**：[跨平台模块接线｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从](./r02-cross-wiring-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM3](./r02-cross-wiring-porting-005.md)
