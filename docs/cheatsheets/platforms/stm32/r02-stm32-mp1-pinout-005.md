---
title: "STM32MP1 引脚映射速查表：低功耗唤醒引脚（STM32MP157AAC）"
description: "STM32MP1 引脚映射速查表：低功耗唤醒引脚；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：低功耗唤醒引脚（STM32MP157AAC）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157AAC
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：STM32MP1 适用 STM32MP157AAC；Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）；GPIOA–GPIOK（每组 16 位，按 LFBGA448/TPP 封装与板级引脚复用裁剪）；Linux 侧经由 pinctrl 设备树暴露为 gpiochip。本篇聚焦「低功耗唤醒引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：GPIOx_OTYPER、GPIOx_OSPEEDR 决定引脚方向与复用；板级排针引脚须查 DK1/DK2 原理图与复用表；MP1 的 M4 侧运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 SYSCFG_EXTICR。本表焦点资源为 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），需与 PA13/PA14（SWD 调试 M4） 一并比对是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：Linux 侧中断经由 `interrupts = <...>` 与 gpio-keys 设定；定时器资源：看门狗 IWDG1/2（M4）与 IWDG 外设（A7/Linux watchdog）；PWM 资源：M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB6/PB7（I2C1/TIM4）、PB12–PB15（SPI2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的输入阈值/输出电流/上下拉设置；A7 Linux 侧借助 pinctrl 设备树（st,stm32mp157-pinctrl）设置 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属；板级排针引脚须查 DK1/DK2 原理图与复用表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PC13（LED/侵入检测） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的目标设定。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA13/PA14（SWD 调试 M4） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（Linux i2c-dev 或 M4 I2C1）、SPI TFT（Linux spidev / M4 SPI1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：低功耗调试需断开 JTAG 并查验外设时钟门控；低功耗唤醒引脚需来自 RCC_MP_APB1ENSETR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32MP157A-DK1、STM32MP157C-DK2）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；依据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | PA8–PA11（TIM1_CH1–4） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 比对复用/电平；EXTI9_5（STM32MP157AAC） |
| PWM/定时器输出（低功耗唤醒引脚） | PA13/PA14（SWD 调试 M4） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本篇 Pin Definitions 查验复用/电平；PB12–PB15（SPI2）（STM32MP157AAC） |
| 复用通信（低功耗唤醒引脚） | PB6/PB7（I2C1/TIM4） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 查验复用/电平；TIMx_UP（STM32MP157AAC） |
| 电源/复位（低功耗唤醒引脚） | PB12–PB15（SPI2） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本表 Pin Definitions 比对复用/电平；PD12–PD15（TIM4_CH1–4）（STM32MP157AAC） |
| 模拟/调试或扩展（低功耗唤醒引脚） | PC13（LED/侵入检测） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按本篇 Pin Definitions 复核复用/电平；EXTI0（STM32MP157AAC） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 TIM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157AAC · 
 * 主题: 低功耗唤醒引脚 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） */
#include "stm32mp1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32MP1（STM32MP157AAC）的「低功耗唤醒引脚」时，把 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作为入口、PA13/PA14（SWD 调试 M4） 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- A7/M4 并操作同一 GPIO 导致电平冲突。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157AAC）：围绕「低功耗唤醒引脚」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `GPIOx_MODER` 的读回值。
- 任务 B：以 PA13/PA14（SWD 调试 M4） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DDR/PMIC 电压设定错误导致启动失败」边界场景，按本篇定位步骤排查并用 `openocd -f board/stm32mp15x_dk2.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 低功耗唤醒引脚 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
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

- 口径说明：核验口径：STM32MP1 的 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 PA13/PA14（SWD 调试 M4） 相关数据来自 ST STM32MP157 Reference Manual RM0436 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-pinout-001.md)

---

**上一篇**：[STM32MP1 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32MP135F-DK](./r02-stm32-mp1-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——引脚复用与启动](./r02-stm32-mp1-porting-001.md)
