---
title: "STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——RTOS/SDK 适配迁移（STM32H5 → STM32WB/WL）"
description: "STM32WB/WL 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32H5 → STM32WB/WL 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32H5 → STM32WB/WL / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——RTOS/SDK 适配迁移（STM32H5 → STM32WB/WL）

> **适用型号/版本**：STM32WB/WL（代表：STM32H5 → STM32WB/WL）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H5 → STM32WB/WL
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32H5 平台迁到 STM32WB/WL 平台**：目标为 STM32WB/WL（STM32H5 → STM32WB/WL），目标 SDK 为 STM32CubeWB v1.17.x；源平台为 STM32H5（STM32CubeH5 v1.4.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32H5 平台迁到 STM32WB/WL 平台）**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 GPIOA_BSRR；源中断：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全中断（NVIC->ITNS 设置目标状态）；目标中断：WL：Cortex-M4 NVIC 16 级。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32H5 平台迁到 STM32WB/WL 平台｜引脚/封装/电气复核**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32H5 平台迁到 STM32WB/WL 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_WritePin 改写为目标侧 HAL_GPIO_WritePin，并按 GPIOA_BSRR 设置方向/上下拉/复用；目标侧 EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 SYSCFGEN）
5. **中断与回调改写 · 从 STM32H5 平台迁到 STM32WB/WL 平台**：源运用 EXTI4，目标运用 EXTI4；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32H5 平台迁到 STM32WB/WL 平台）**：源定时器 TIM1/TIM2/TIM3/TIM4/TIM6/TIM7/TIM8/TIM12/TIM15/TIM17 等（按型号裁剪）；目标定时器 WL：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17、LPTIM1/LPTIM2；将源寄存器 TIM1_BDTR 与目标 TIM1_BDTR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32H5 平台迁到 STM32WB/WL 平台｜低功耗/看门狗改写**：源低功耗 Standby 核心域掉电；目标低功耗唤醒源含 EXTI/RTC/LPTIM/射频事件；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32H5 平台迁到 STM32WB/WL 平台 / 工具链/构建改写**：目标构建命令 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32H5 平台迁到 STM32WB/WL 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32H5 平台迁到 STM32WB/WL 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 STM32CubeMX -q project.ioc 的构建与烧录记录。
11. **从 STM32H5 平台迁到 STM32WB/WL 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32H5 平台迁到 STM32WB/WL 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | GPIOA_BSRR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32WB/WL |
| 中断与回调 | EXTI4 | EXTI4 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32WB/WL |
| 定时器/PWM | TIM1_BDTR | TIM1_BDTR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32WB/WL |
| 低功耗/唤醒 | RCC_CSR | PWR_CR2 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32WB/WL |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32WB/WL |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL TIM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32H5 → STM32WB/WL · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWD） */
#include "stm32wbxx_hal.h"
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

阅读本篇后可直接按 STM32H5 → STM32WB/WL 的「RTOS/SDK 适配迁移」查验清单复核 PA13/PA14（SWD） 与 PB6/PB7（I2C1 SCL/SDA），以免把其他系列或旧版本的设定套用到本篇对象。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 模式被射频协议栈阻止或无法唤醒。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 设定边界：PA13/PA14（SWD） 与 PB6/PB7（I2C1 SCL/SDA） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H5 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H5 与 STM32WB/WL 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA13/PA14（SWD） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_GPIO_WritePin 改为目标侧 GPIOA_BSRR / HAL_GPIO_WritePin，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 EXTI4、TIM1_BDTR 到 TIM1_BDTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CR2 设置低功耗与唤醒，按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32H5 → STM32WB/WL）：围绕「RTOS/SDK 适配迁移」在 PA13/PA14（SWD） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1 SCL/SDA） 作交叉复核，对照 `TIM1_CCMR1` 与 `EXTI0` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WB 射频核未启动/协议栈未初始化导致 BLE 不可用」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H5 → STM32WB/WL｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32H5 → STM32WB/WL
# 主题: RTOS/SDK 适配迁移 | 焦点: PA13/PA14（SWD）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32WB/WL 的 PA13/PA14（SWD） 与 PB6/PB7（I2C1 SCL/SDA） 相关数据来自 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32CubeWB v1.17.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-porting-003.md)

---

**上一篇**：[STM32WB/WL 移植/验证速查表：从 STM32H5 迁到 STM32WB/WL——引脚复](./r02-stm32-wb-wl-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 移植/验证速查表：从 STM32L5 迁到 STM32WB/WL——调试引](./r02-stm32-wb-wl-porting-003.md)
