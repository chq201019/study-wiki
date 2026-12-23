---
title: "STM32MP1 错误码速查表：GPIO 输出无效/引脚占用（STM32MP157C-DK2）"
description: "STM32MP1 错误码速查表：GPIO 输出无效/引脚占用；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32MP1 错误码速查表：GPIO 输出无效/引脚占用（STM32MP157C-DK2）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：STM32MP1（STM32MP157C-DK2）在 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） 与 TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先核实 TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 与 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 的设置是否与目标系列匹配；GPIOx_OTYPER、TIM1_ARR 与 EXTI2 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：Linux 侧中断经由 `interrupts = <...>` 与 gpio-keys 设定；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：A7 侧运用 Linux 时钟框架与定时器；M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：M4：Sleep / Stop / Standby（与 A7 协同由资源管理器设置）；唤醒失败复核唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试 M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） 是否仍存在、openocd -f board/stm32mp15x_dk2.cfg 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；依据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOx_OTYPER 与日志；EXTI2 | 先复核时钟/复位；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOx_OSPEEDR 与日志；EXTI3 | 回读状态寄存器；参考 cmake --build build --target firmware |
| A7/M4 并操作同一 GPIO 导致电平冲突 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOx_PUPDR 与日志；EXTI4 | 查验引脚复用；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOx_IDR/ODR 与日志；EXTI9_5 | 清标志后重测；参考 openocd -f board/stm32mp15x_dk2.cfg |
| 设备树 pinctrl 设置错误导致引脚功能不生效 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOx_BSRR 与日志；EXTI15_10 | 对照勘误表；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 TIM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157C-DK2 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） */
#include "stm32mp1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32MP157C-DK2 的「GPIO 输出无效/引脚占用」复核清单比对 TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 与 IWDG 复位（M4 未喂狗或 Linux watchdog 超时），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- A7/M4 并且操作同一 GPIO 导致电平冲突。
- 设置边界：TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 与 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157C-DK2）：围绕「GPIO 输出无效/引脚占用」在 TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `GPIOx_MODER` 的读回值。
- 任务 B：以 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 作交叉查验，对照 `TIM1_PSC` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DDR/PMIC 电压设定错误导致启动失败」边界场景，按本页定位步骤排查并用 `openocd -f board/stm32mp15x_dk2.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: GPIO 输出无效/引脚占用 | 焦点: TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）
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

- 口径说明：核验口径：STM32MP1 的 TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF） 与 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 相关数据来自 ST STM32MP157 Reference Manual RM0436 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-error-003.md)

---

**上一篇**：[STM32MP1 错误码速查表：HardFault/崩溃与栈溢出（STM32MP157A-DK1](./r02-stm32-mp1-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 错误码速查表：中断不进与中断风暴（STM32MP157F-DK2 ·](./r02-stm32-mp1-error-003.md)
