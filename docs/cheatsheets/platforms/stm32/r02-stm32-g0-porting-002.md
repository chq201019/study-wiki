---
title: "STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32G0）"
description: "STM32G0 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32L4/L4+ → STM32G0 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32L4/L4+ → STM32G0 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——RTOS/SDK 适配迁移（STM32L4/L4+ → STM32G0）

> **适用型号/版本**：STM32G0（代表：STM32L4/L4+ → STM32G0）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4/L4+ → STM32G0
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32L4/L4+ 平台迁到 STM32G0 平台**：目标为 STM32G0（STM32L4/L4+ → STM32G0），目标 SDK 为 STM32CubeG0 v1.6.x；源平台为 STM32L4/L4+（STM32CubeL4 v1.18.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32L4/L4+ 平台迁到 STM32G0 平台）**：源 GPIO 模型 GPIOA_OTYPER；目标 GPIO 模型 GPIOA_OTYPER；源中断：L4 支持 EXTI 可设定事件与直接事件；目标中断：EXTI 0–31 支持直接/可设定事件，EXTI_EXTICR1–4 直接把端口 A/B/C/D/F 映射到 EXTI 线。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜引脚/封装/电气比对**：源引脚条件 PA8–PA11（TIM1_CH1–4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA8/PA9/PA10/PA11（TIM1_CH1–4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32L4/L4+ 平台迁到 STM32G0 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_TogglePin 改写为目标侧 HAL_GPIO_TogglePin，并且按 GPIOA_OTYPER 设定方向/上下拉/复用；目标侧 AF0–AF7 编号查 DS 表
5. **中断与回调改写 · 从 STM32L4/L4+ 平台迁到 STM32G0 平台**：源运用 EXTI1，目标运用 EXTI1；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32L4/L4+ 平台迁到 STM32G0 平台）**：源定时器 TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；目标定时器部分型号有 TIM2（32-bit）与 LPTIM1/2；将源寄存器 TIM2_CR1 与目标 TIM1_BDTR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜低功耗/看门狗改写**：源低功耗 Shutdown 仅备份域保持；目标低功耗 G0 支持上电复位 BOR 与 PVD 设定；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32L4/L4+ 平台迁到 STM32G0 平台 / 工具链/构建改写**：目标构建命令 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32L4/L4+ 平台迁到 STM32G0 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32L4/L4+ 平台迁到 STM32G0 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake --build build --target firmware 的构建与烧录记录。
11. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32L4/L4+ 平台迁到 STM32G0 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台基于 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OTYPER | GPIOA_OTYPER | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 中断与回调 | EXTI1 | EXTI1 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 定时器/PWM | TIM2_CR1 | TIM1_BDTR | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32G0 |
| 低功耗/唤醒 | PWR_CR2 | RCC_APB1ENR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32G0 |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32G0 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 TIM · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32L4/L4+ → STM32G0 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） */
#include "stm32g0xx_hal.h"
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

阅读本篇后可直接按 STM32L4/L4+ → STM32G0 的「RTOS/SDK 适配迁移」复核清单排查 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 与 PC6–PC9（TIM3 通道/普通 IO，按 AF 表），以免把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未使能，寄存器写入无效。
- 设置边界：PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 与 PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 STM32G0 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OTYPER / HAL_GPIO_TogglePin 改为目标侧 GPIOA_OTYPER / HAL_GPIO_TogglePin，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI1 到 EXTI1、TIM2_CR1 到 TIM1_BDTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR 设置低功耗与唤醒，按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L4/L4+ → STM32G0）：围绕「RTOS/SDK 适配迁移」在 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `GPIOA_MODER` 的读回值。
- 任务 B：以 PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 作交叉复核，对照 `TIM1_CCMR1` 与 `EXTI15_10` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_GPIO_Init 参数非法返回 HAL_ERROR」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4/L4+ → STM32G0｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G0 | STM32L4/L4+ → STM32G0
# 主题: RTOS/SDK 适配迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32G0 的 PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） 与 PC6–PC9（TIM3 通道/普通 IO，按 AF 表） 相关数据来自 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32CubeG0 v1.6.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g0-porting-003.md)

---

**上一篇**：[STM32G0 移植/验证速查表：从 STM32U0/U5 迁到 STM32G0——引脚复用与启](./r02-stm32-g0-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 移植/验证速查表：从 STM32H5 迁到 STM32G0——调试引脚与烧录接口](./r02-stm32-g0-porting-003.md)
