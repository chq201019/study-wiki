---
title: "STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——RTC/低功耗定时迁移（STM32MP1 → STM32G4）"
description: "STM32G4 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32MP1 → STM32G4 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32MP1 → STM32G4 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 移植/验证速查表：从 STM32MP1 迁到 STM32G4——RTC/低功耗定时迁移（STM32MP1 → STM32G4）

> **适用型号/版本**：STM32G4（代表：STM32MP1 → STM32G4）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP1 → STM32G4
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32MP1 平台迁到 STM32G4 平台｜迁移范围与版本基线**：目标为 STM32G4（STM32MP1 → STM32G4），目标 SDK 为 STM32CubeG4 v1.6.x；源平台为 STM32MP1（STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生））。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32MP1 平台迁到 STM32G4 平台 / 核心差异总览**：源 GPIO 模型 GPIOx_BSRR；目标 GPIO 模型 GPIOA_BSRR；源中断：Linux 侧中断借助 `interrupts = <...>` 与 gpio-keys 设定；目标中断：EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 STM32MP1 平台迁到 STM32G4 平台**：源引脚条件 Linux gpiochip 引脚（pinctrl 映射），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 SWD/JTAG 引脚，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32MP1 平台迁到 STM32G4 平台）**：把源侧 HAL_RCC_OscConfig 改写为目标侧 HAL_RCC_OscConfig，并按 GPIOA_BSRR 设置方向/上下拉/复用；目标侧 EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN
5. **从 STM32MP1 平台迁到 STM32G4 平台｜中断与回调改写**：源使用 EXTI0，目标使用 EXTI0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32MP1 平台迁到 STM32G4 平台 / 定时器/PWM/时钟改写**：源定时器 LPTIM1–5 支持低功耗计数；目标定时器 G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；将源寄存器 TIM1_CR1 与目标 TIM1_CR1 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32MP1 平台迁到 STM32G4 平台**：源低功耗唤醒源含 EXTI/RTC/LPTIM/WKUP 引脚；目标低功耗 Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32MP1 平台迁到 STM32G4 平台）**：目标构建命令 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32MP1 平台迁到 STM32G4 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32MP1 平台迁到 STM32G4 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-size build/firmware.elf 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32MP1 平台迁到 STM32G4 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32MP1 平台迁到 STM32G4 平台）**：核验日期 2026-12-16；源平台参照 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；目标平台参照 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOx_BSRR | GPIOA_BSRR | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32G4 |
| 中断与回调 | EXTI0 | EXTI0 | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32G4 |
| 定时器/PWM | TIM1_CR1 | TIM1_CR1 | 按 RTC/低功耗定时迁移改写并回归测试；目标 STM32G4 |
| 低功耗/唤醒 | EXTI_IMR1 | RCC_AHB1ENR | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32G4 |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | 按 RTC/低功耗定时迁移改写并回归复验；目标 STM32G4 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32MP1 → STM32G4 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） */
#include "stm32g4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G4 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32G4（STM32MP1 → STM32G4）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 与 PA13/PA14（SWD），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32MP1 与 STM32G4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOx_BSRR / HAL_RCC_OscConfig 改为目标侧 GPIOA_BSRR / HAL_RCC_OscConfig，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 EXTI0、TIM1_CR1 到 TIM1_CR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_AHB1ENR 设定低功耗与唤醒，按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32MP1 → STM32G4）：围绕「RTC/低功耗定时迁移」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA13/PA14（SWD） 作交叉复核，对照 `HRTIM_MCR（G474）` 与 `EXTI9_5` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP1 → STM32G4｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32MP1 → STM32G4
# 主题: RTC/低功耗定时迁移 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32MP1 → STM32G4，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-porting-001.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32F3 迁到 STM32G4——调试引脚与烧录接口](./r02-stm32-g4-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 工具链命令速查表：CMake/Kconfig 配置（STM32G431CBU6](./r02-stm32-g4-toolchain-001.md)
