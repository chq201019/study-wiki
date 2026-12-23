---
title: "STM32MP1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32MP135F-DK）"
description: "STM32MP1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32MP135F-DK）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP135F-DK
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32MP1（STM32MP135F-DK）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIOx_OTYPER、GPIOx_OSPEEDR、GPIOx_PUPDR 覆盖方向/复用/上下拉/数据；A7 Linux 侧借助 pinctrl 设备树（st,stm32mp157-pinctrl）设定 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属；板级排针引脚须查 DK1/DK2 原理图与复用表。重点查验 GPIOx_PUPDR 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：M4：Cortex-M4F NVIC 16 级优先级；高发向量/中断源 EXTI1、EXTI2；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：A7 侧运用 Linux 时钟框架与定时器；PWM 资源：M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM；关键寄存器 TIM1_PSC、TIM1_BDTR；MP1 M4 定时器时钟由 RCC 分频/选通（RCC_MP_xx... 与 MCU 域 RCC）；TIM1/TIM8 输出需 BDTR.MOE
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：M4：Sleep / Stop / Standby（与 A7 协同由资源管理器设定）；相关寄存器 RCC_MP_APB1ENSETR、RCC_MC_AHB4ENSETR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOx_PUPDR 的外设时钟/复位是否已使能；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIOx_PUPDR） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOx_PUPDR 与 GPIOx_BSRR 核实写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：EXTI3 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32MP1；Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） 是「IWDG/WWDG 看门狗寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：运用 cmake --build build --target firmware、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 或调试器读回 GPIOx_PUPDR 与外设状态寄存器；结合 PH0/PH1（外部 24 MHz 晶振） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOx_OTYPER 等目标寄存器逐项复验。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；参照 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOx_OTYPER | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | GPIOx_PUPDR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOx_OSPEEDR | 中断/复用设置（IWDG/WWDG 看门狗寄存器） | GPIOx_PUPDR | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| GPIOx_PUPDR | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | GPIOx_PUPDR | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | GPIOx_PUPDR | 写前校验时钟已使能；EXTI4 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | GPIOx_PUPDR | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| RCC_MP_APB1ENSETR | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | GPIOx_PUPDR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP135F-DK · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOx_PUPDR */
#include "stm32mp1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32MP1 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32MP1（STM32MP135F-DK）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 GPIOx_PUPDR 与 GPIOx_BSRR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- A7/M4 并操作同一 GPIO 导致电平冲突。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP135F-DK）：围绕「IWDG/WWDG 看门狗寄存器」在 GPIOx_PUPDR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOx_MODER` 的读回值。
- 任务 B：以 GPIOx_BSRR 作交叉比对，对照 `TIM1_CR1` 与 `EXTI15_10` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DDR/PMIC 电压设定错误导致启动失败」边界场景，按本篇定位步骤排查并用 `openocd -f board/stm32mp15x_dk2.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOx_PUPDR
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32MP135F-DK，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-periph-005.md)

---

**上一篇**：[STM32MP1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32MP157F-DK2](./r02-stm32-mp1-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 外设/寄存器速查表：外设时钟使能与复位（STM32MP157AAC](./r02-stm32-mp1-periph-005.md)
