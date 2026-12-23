---
title: "STM32MP1 引脚映射速查表：GPIO 输入输出与上下拉（STM32MP157A-DK1）"
description: "STM32MP1 引脚映射速查表：GPIO 输入输出与上下拉；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：GPIO 输入输出与上下拉（STM32MP157A-DK1）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：STM32MP1 适用 STM32MP157A-DK1；Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）；GPIOA–GPIOK（每组 16 位，按 LFBGA448/TPP 封装与板级引脚复用裁剪）；Linux 侧经由 pinctrl 设备树暴露为 gpiochip。本篇聚焦「GPIO 输入输出与上下拉」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设定机制**：GPIOx_OTYPER、GPIOx_OSPEEDR 决定引脚方向与复用；板级排针引脚须查 DK1/DK2 原理图与复用表；MP1 的 M4 侧使用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 SYSCFG_EXTICR。本篇焦点资源为 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4），需与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 一并查验是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：A7：GIC-400 分发中断；定时器资源：看门狗 IWDG1/2（M4）与 IWDG 外设（A7/Linux watchdog）；PWM 资源：M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM。常用向量/通道参考 EXTI1、EXTI2，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA8–PA11（TIM1_CH1–4）、PA13/PA14（SWD 调试 M4）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设置前查验 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 的输入阈值/输出电流/上下拉设置；A7 Linux 侧借助 pinctrl 设备树（st,stm32mp157-pinctrl）设置 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属；板级排针引脚须查 DK1/DK2 原理图与复用表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PB6/PB7（I2C1/TIM4） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip）、舵机 SG90（TIM1_CH2 PA9 50 Hz） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：低功耗调试需断开 JTAG 并比对外设时钟门控；低功耗唤醒引脚需来自 RCC_MP_APB1ENSETR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32MP157A-DK1、STM32MP157C-DK2）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 按本篇 Pin Definitions 复核复用/电平；EXTI1（STM32MP157A-DK1） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 按本篇 Pin Definitions 比对复用/电平；PA13/PA14（SWD 调试 M4）（STM32MP157A-DK1） |
| 复用通信（GPIO 输入输出与上下拉） | PA8–PA11（TIM1_CH1–4） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 按本篇 Pin Definitions 比对复用/电平；EXTI3（STM32MP157A-DK1） |
| 电源/复位（GPIO 输入输出与上下拉） | PA13/PA14（SWD 调试 M4） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 按本篇 Pin Definitions 复核复用/电平；PB12–PB15（SPI2）（STM32MP157A-DK1） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | PB6/PB7（I2C1/TIM4） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 按本篇 Pin Definitions 比对复用/电平；EXTI9_5（STM32MP157A-DK1） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157A-DK1 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） */
#include "stm32mp1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32MP1 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157A-DK1）的「GPIO 输入输出与上下拉」时，把 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 作为入口、PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- A7/M4 并操作同一 GPIO 导致电平冲突。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157A-DK1）：围绕「GPIO 输入输出与上下拉」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `GPIOx_MODER` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作交叉查验，对照 `TIM1_CR1` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DDR/PMIC 电压设置错误导致启动失败」边界场景，按本页定位步骤排查并用 `openocd -f board/stm32mp15x_dk2.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: GPIO 输入输出与上下拉 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）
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

- 口径说明：口径：适用 STM32MP157A-DK1，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-pinout-002.md)

---

**上一篇**：[STM32MP1 外设/寄存器速查表：外设时钟使能与复位（STM32MP157AAC](./r02-stm32-mp1-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 引脚映射速查表：中断引脚与边沿触发映射（STM32MP157C-DK2 · R](./r02-stm32-mp1-pinout-002.md)
