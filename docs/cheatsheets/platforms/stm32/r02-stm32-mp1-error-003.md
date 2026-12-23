---
title: "STM32MP1 错误码速查表：中断不进与中断风暴（STM32MP157F-DK2）"
description: "STM32MP1 错误码速查表：中断不进与中断风暴；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 错误码速查表：中断不进与中断风暴（STM32MP157F-DK2）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：STM32MP1（STM32MP157F-DK2）在 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 IWDG 复位（M4 未喂狗或 Linux watchdog 超时） 与 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：IWDG 复位（M4 未喂狗或 Linux watchdog 超时）；DDR/PMIC 电压设置错误导致启动失败。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板复验重点 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） 与 A7/M4 并且操作同一 GPIO 导致电平冲突的设置是否与目标系列匹配；GPIOx_AFRL/AFRH、TIM1_CCMR1 与 EXTI3 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **中断不进与中断风暴｜定位命令与日志**：dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio；gpioinfo；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 中断不进与中断风暴**：Linux 侧中断借助 `interrupts = <...>` 与 gpio-keys 设定；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：M4 侧 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM12–TIM17（按型号）；M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：A7 Linux：Suspend to RAM / Deep sleep 由 PSCI 与 STPMIC1 管理；唤醒失败查验唤醒源设定与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 arm-none-eabi-gcc --version 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 DDR/PMIC 电压设定错误导致启动失败是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| IWDG 复位（M4 未喂狗或 Linux watchdog 超时） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOx_AFRL/AFRH 与日志；EXTI3 | 先复核时钟/复位；参考 dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio |
| DDR/PMIC 电压设定错误导致启动失败 | 中断不进与中断风暴相关现象/触发条件 | 查 SYSCFG_EXTICR1–4 与日志；EXTI4 | 回读状态寄存器；参考 gpioinfo |
| HardFault_Handler（M4 侧非法访问/栈溢出） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOx_MODER 与日志；EXTI9_5 | 查验引脚复用；参考 arm-none-eabi-gcc --version |
| Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOx_OTYPER 与日志；EXTI15_10 | 清标志后重测；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIOx_OSPEEDR 与日志；TIMx_UP | 对照勘误表；参考 cmake --build build --target firmware |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 EXTI · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157F-DK2 · 
 * 主题: 中断不进与中断风暴 | 焦点: Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） */
#include "stm32mp1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

围绕 STM32MP1 的「中断不进与中断风暴」，先在实板或仿真中测试 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用），再对照 A7/M4 并且操作同一 GPIO 导致电平冲突与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（M4 未喂狗或 Linux watchdog 超时）。
- DDR/PMIC 电压设定错误导致启动失败。
- HardFault_Handler（M4 侧非法访问/栈溢出）。
- 复现边界：的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157F-DK2）：围绕「中断不进与中断风暴」在 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `GPIOx_BSRR` 的读回值。
- 任务 B：以 A7/M4 并且操作同一 GPIO 导致电平冲突作交叉排查，对照 `TIM1_ARR` 与 `TIMx_CCx` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 中断不进与中断风暴 | 焦点: Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：本页围绕「中断不进与中断风暴」整理，焦点 Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-error-001.md)

---

**上一篇**：[STM32MP1 错误码速查表：GPIO 输出无效/引脚占用（STM32MP157C-DK2](./r02-stm32-mp1-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM](./r02-stm32-mp1-periph-001.md)
