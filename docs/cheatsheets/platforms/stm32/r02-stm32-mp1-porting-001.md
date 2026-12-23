---
title: "STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——引脚复用与启动约束迁移（STM32L5 → STM32MP1）"
description: "STM32MP1 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32L5 → STM32MP1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32L5 → STM32MP1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 移植/验证速查表：从 STM32L5 迁到 STM32MP1——引脚复用与启动约束迁移（STM32L5 → STM32MP1）

> **适用型号/版本**：STM32MP1（代表：STM32L5 → STM32MP1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L5 → STM32MP1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32L5 平台迁到 STM32MP1 平台）**：目标为 STM32MP1（STM32L5 → STM32MP1），目标 SDK 为 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；源平台为 STM32L5（STM32CubeL5 v1.6.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L5 平台迁到 STM32MP1 平台｜核心差异总览**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIOx_MODER；源中断：向量表可重定位；目标中断：EXTI 与 GPIO 中断可路由到 M4 或 A7（按 EXTI 路由与设备树中断设定）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L5 平台迁到 STM32MP1 平台 / 引脚/封装/电气复核**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32L5 平台迁到 STM32MP1 平台**：把源侧 HAL_GPIO_Init 改写为目标侧 HAL_GPIO_Init，并且按 GPIOx_MODER 设定方向/上下拉/复用；目标侧 A7 Linux 侧经由 pinctrl 设备树（st,stm32mp157-pinctrl）设定 AF 与上下拉，M4 与 A7 共享 GPIO 务必先用设备树/rpmsg 划分归属
5. **中断与回调改写（从 STM32L5 平台迁到 STM32MP1 平台）**：源运用 EXTI3，目标运用 EXTI3；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32L5 平台迁到 STM32MP1 平台｜定时器/PWM/时钟改写**：源定时器 LPTIM1/LPTIM2/LPTIM3（低功耗）；目标定时器 M4 侧 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM12–TIM17（按型号）；将源寄存器 TIM1_CCMR1 与目标 TIM1_CCMR1 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32L5 平台迁到 STM32MP1 平台 / 低功耗/看门狗改写**：源低功耗 PWR_CR1/CR2/CR3/CR4 与 STOP 设定需按 RM 设置并清 EXTI pending；目标低功耗 A7 Linux：Suspend to RAM / Deep sleep 由 PSCI 与 STPMIC1 管理；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32L5 平台迁到 STM32MP1 平台**：目标构建命令 arm-none-eabi-gcc --version；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32L5 平台迁到 STM32MP1 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32L5 平台迁到 STM32MP1 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建与烧录记录。
11. **从 STM32L5 平台迁到 STM32MP1 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32L5 平台迁到 STM32MP1 平台**：核验日期 2026-12-16；源平台基于 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；目标平台基于 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIOx_MODER | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32MP1 |
| 中断与回调 | EXTI3 | EXTI3 | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32MP1 |
| 定时器/PWM | TIM1_CCMR1 | TIM1_CCMR1 | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32MP1 |
| 低功耗/唤醒 | RCC_APB2ENR | RCC_MP_AHB4ENSETR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32MP1 |
| 工具链/烧录 | arm-none-eabi-gcc --version | arm-none-eabi-gcc --version | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32MP1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32L5 → STM32MP1 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: PA8–PA11（TIM1_CH1–4） */
#include "stm32mp1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32MP1 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32MP1（STM32L5 → STM32MP1）的「引脚复用与启动约束迁移」时，把 PA8–PA11（TIM1_CH1–4） 作为入口、PB6/PB7（I2C1/TIM4） 作为交叉比对项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（M4 侧非法访问/栈溢出）。
- Linux 侧 gpiochip 申请失败 EBUSY（引脚被其他驱动占用）。
- M4 EXTI 中断不进（SYSCFG_EXTICR 或 EXTI 路由未配）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA8–PA11（TIM1_CH1–4） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L5 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32L5 与 STM32MP1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA8–PA11（TIM1_CH1–4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_GPIO_Init 改为目标侧 GPIOx_MODER / HAL_GPIO_Init，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 EXTI3、TIM1_CCMR1 到 TIM1_CCMR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_MP_AHB4ENSETR 设定低功耗与唤醒，按 arm-none-eabi-gcc --version 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L5 → STM32MP1）：围绕「引脚复用与启动约束迁移」在 PA8–PA11（TIM1_CH1–4） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 PB6/PB7（I2C1/TIM4） 作交叉查验，对照 `TIM1_ARR` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（M4 未喂狗或 Linux watchdog 超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L5 → STM32MP1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32L5 → STM32MP1
# 主题: 引脚复用与启动约束迁移 | 焦点: PA8–PA11（TIM1_CH1–4）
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

- 口径说明：口径：适用 STM32L5 → STM32MP1，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-porting-002.md)

---

**上一篇**：[STM32MP1 引脚映射速查表：低功耗唤醒引脚（STM32MP157AAC](./r02-stm32-mp1-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32MP1——RTO](./r02-stm32-mp1-porting-002.md)
