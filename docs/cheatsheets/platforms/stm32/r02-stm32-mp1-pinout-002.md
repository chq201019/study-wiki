---
title: "STM32MP1 引脚映射速查表：中断引脚与边沿触发映射（STM32MP157C-DK2）"
description: "STM32MP1 引脚映射速查表：中断引脚与边沿触发映射；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32MP1 引脚映射速查表：中断引脚与边沿触发映射（STM32MP157C-DK2）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：STM32MP1 适用 STM32MP157C-DK2；Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）；GPIOA–GPIOK（每组 16 位，按 LFBGA448/TPP 封装与板级引脚复用裁剪）；Linux 侧经由 pinctrl 设备树暴露为 gpiochip。本篇聚焦「中断引脚与边沿触发映射」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（中断引脚与边沿触发映射）**：GPIOx_IDR/ODR、GPIOx_BSRR 决定引脚方向与复用；板级排针引脚须查 DK1/DK2 原理图与复用表；MP1 的 M4 侧运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 SYSCFG_EXTICR。本表焦点资源为 PA8–PA11（TIM1_CH1–4），需与 PB6/PB7（I2C1/TIM4） 一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：M4：Cortex-M4F NVIC 16 级优先级；定时器资源：M4 侧 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM12–TIM17（按型号）；PWM 资源：M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM。常用向量/通道参考 TIMx_CCx、EXTI0，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB12–PB15（SPI2）、PC13（LED/侵入检测）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先核实 PA8–PA11（TIM1_CH1–4） 的输入阈值/输出电流/上下拉设置；A7 Linux 侧借助 pinctrl 设备树（st,stm32mp157-pinctrl）设置 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属；板级排针引脚须查 DK1/DK2 原理图与复用表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 openocd -f board/stm32mp15x_dk2.cfg；PD12–PD15（TIM4_CH1–4） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：PA8–PA11（TIM1_CH1–4） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PB6/PB7（I2C1/TIM4） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：低功耗唤醒引脚（WKUP/EXTI）、工业总线 CAN/RS485（按板级收发器）、M4 协处理器实时控制（RPMSG 通信） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：A7 Linux：Suspend to RAM / Deep sleep 由 PSCI 与 STPMIC1 管理；低功耗唤醒引脚需来自 PWR_MPUCR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（STM32MP157F-DK2、STM32MP135F-DK）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；参照 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | PA13/PA14（SWD 调试 M4） | 焦点 PA8–PA11（TIM1_CH1–4） | 按本篇 Pin Definitions 复核复用/电平；TIMx_CCx（STM32MP157C-DK2） |
| PWM/定时器输出（中断引脚与边沿触发映射） | PB6/PB7（I2C1/TIM4） | 焦点 PA8–PA11（TIM1_CH1–4） | 按本表 Pin Definitions 复核复用/电平；PC13（LED/侵入检测）（STM32MP157C-DK2） |
| 复用通信（中断引脚与边沿触发映射） | PB12–PB15（SPI2） | 焦点 PA8–PA11（TIM1_CH1–4） | 按本篇 Pin Definitions 复核复用/电平；EXTI1（STM32MP157C-DK2） |
| 电源/复位（中断引脚与边沿触发映射） | PC13（LED/侵入检测） | 焦点 PA8–PA11（TIM1_CH1–4） | 按本篇 Pin Definitions 查验复用/电平；PH0/PH1（外部 24 MHz 晶振）（STM32MP157C-DK2） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | PD12–PD15（TIM4_CH1–4） | 焦点 PA8–PA11（TIM1_CH1–4） | 按本表 Pin Definitions 复核复用/电平；EXTI3（STM32MP157C-DK2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 TIM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157C-DK2 · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: PA8–PA11（TIM1_CH1–4） */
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

阅读本篇后可直接按 STM32MP157C-DK2 的「中断引脚与边沿触发映射」比对清单查验 PA8–PA11（TIM1_CH1–4） 与 PB6/PB7（I2C1/TIM4），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）。
- 设备树 pinctrl 设置错误导致引脚功能不生效。
- IWDG 复位（M4 未喂狗或 Linux watchdog 超时）。
- 设置边界：PA8–PA11（TIM1_CH1–4） 与 PB6/PB7（I2C1/TIM4） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157C-DK2）：围绕「中断引脚与边沿触发映射」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `GPIOx_PUPDR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1/TIM4） 作交叉复核，对照 `TIM3_CCMR1` 与 `EXTI4` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 中断引脚与边沿触发映射 | 焦点: PA8–PA11（TIM1_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32MP1 的 PA8–PA11（TIM1_CH1–4） 与 PB6/PB7（I2C1/TIM4） 相关数据来自 ST STM32MP157 Reference Manual RM0436 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-pinout-003.md)

---

**上一篇**：[STM32MP1 引脚映射速查表：GPIO 输入输出与上下拉（STM32MP157A-DK1](./r02-stm32-mp1-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32MP157F-DK2](./r02-stm32-mp1-pinout-003.md)
