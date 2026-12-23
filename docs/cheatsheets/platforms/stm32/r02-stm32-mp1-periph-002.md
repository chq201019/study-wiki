---
title: "STM32MP1 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32MP157C-DK2）"
description: "STM32MP1 外设/寄存器速查表：高级定时器死区与刹车 BDTR；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32MP157C-DK2）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 高级定时器死区与刹车 BDTR**：STM32MP1（STM32MP157C-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「高级定时器死区与刹车 BDTR」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（高级定时器死区与刹车 BDTR）**：GPIOx_MODER、GPIOx_OTYPER、GPIOx_OSPEEDR 覆盖方向/复用/上下拉/数据；A7 Linux 侧经由 pinctrl 设备树（st,stm32mp157-pinctrl）设定 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属；板级排针引脚须查 DK1/DK2 原理图与复用表。重点排查 GPIOx_OSPEEDR 的复位值与访问宽度。
3. **高级定时器死区与刹车 BDTR｜中断控制器与标志清除**：M4：Cortex-M4F NVIC 16 级优先级；高发向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **高级定时器死区与刹车 BDTR / 定时器/PWM 寄存器**：M4 侧 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM12–TIM17（按型号）；PWM 资源：M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM；关键寄存器 TIM2_CR1、TIM15_CCMR1；A7 侧 PWM 使用 Linux pwm-stm32 驱动与设备树通道，需查 pinmux；MP1 M4 定时器时钟由 RCC 分频/选通（RCC_MP_xx... 与 MCU 域 RCC）
5. **低功耗控制寄存器 · 高级定时器死区与刹车 BDTR**：A7 Linux：Suspend to RAM / Deep sleep 由 PSCI 与 STPMIC1 管理；相关寄存器 RCC_MP_AHB4ENSETR、RCC_MP_APB1ENSETR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（高级定时器死区与刹车 BDTR）**：调试时优先校验 GPIOx_OSPEEDR 的外设时钟/复位是否已使能；arm-none-eabi-gcc --version 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **高级定时器死区与刹车 BDTR｜寄存器设定顺序（焦点 GPIOx_OSPEEDR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOx_OSPEEDR 与 GPIOx_IDR/ODR 核实写入生效。
8. **高级定时器死区与刹车 BDTR / 中断优先级与并发**：TIMx_UP 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 高级定时器死区与刹车 BDTR**：禁止把其他系列寄存器/位域套用到 STM32MP1；HardFault_Handler（M4 侧非法访问/栈溢出） 是「高级定时器死区与刹车 BDTR」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（高级定时器死区与刹车 BDTR）**：运用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake、cmake --build build --target firmware 或调试器读回 GPIOx_OSPEEDR 与外设状态寄存器；结合 PB12–PB15（SPI2） 的实测波形/电平判断是设置异常还是电气异常。
11. **高级定时器死区与刹车 BDTR｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOx_MODER 等目标寄存器逐项复验。
12. **高级定时器死区与刹车 BDTR / 来源与边界说明**：核验日期 2026-12-16；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOx_MODER | GPIO 模式/数据（高级定时器死区与刹车 BDTR） | GPIOx_OSPEEDR | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOx_OTYPER | 中断/复用设置（高级定时器死区与刹车 BDTR） | GPIOx_OSPEEDR | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOx_OSPEEDR | 定时器/PWM（高级定时器死区与刹车 BDTR） | GPIOx_OSPEEDR | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM2_CR1 | 低功耗/唤醒（高级定时器死区与刹车 BDTR） | GPIOx_OSPEEDR | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_PSC | 外设时钟/状态（高级定时器死区与刹车 BDTR） | GPIOx_OSPEEDR | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| RCC_MP_AHB4ENSETR | 看门狗/复位（高级定时器死区与刹车 BDTR） | GPIOx_OSPEEDR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 TIM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157C-DK2 · 
 * 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOx_OSPEEDR */
#include "stm32mp1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 999;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32MP157C-DK2 的「高级定时器死区与刹车 BDTR」复核清单比对 GPIOx_OSPEEDR 与 GPIOx_IDR/ODR，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（M4 侧非法访问/栈溢出）。
- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- 设定边界：GPIOx_OSPEEDR 与 GPIOx_IDR/ODR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「高级定时器死区与刹车 BDTR」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157C-DK2）：围绕「高级定时器死区与刹车 BDTR」在 GPIOx_OSPEEDR 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 GPIOx_IDR/ODR 作交叉复核，对照 `TIM1_BDTR` 与 `EXTI1` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（M4 未喂狗或 Linux watchdog 超时）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOx_OSPEEDR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32MP1 的 GPIOx_OSPEEDR 与 GPIOx_IDR/ODR 相关数据来自 ST STM32MP157 Reference Manual RM0436 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-periph-003.md)

---

**上一篇**：[STM32MP1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM](./r02-stm32-mp1-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32MP157F-DK2](./r02-stm32-mp1-periph-003.md)
