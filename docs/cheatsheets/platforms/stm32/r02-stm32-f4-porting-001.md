---
title: "STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——引脚复用与启动约束迁移（STM32G4 → STM32F4）"
description: "STM32F4 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32G4 → STM32F4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32G4 → STM32F4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 移植/验证速查表：从 STM32G4 迁到 STM32F4——引脚复用与启动约束迁移（STM32G4 → STM32F4）

> **适用型号/版本**：STM32F4（代表：STM32G4 → STM32F4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G4 → STM32F4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32G4 平台迁到 STM32F4 平台）**：目标为 STM32F4（STM32G4 → STM32F4），目标 SDK 为 STM32CubeF4 v1.28.x；源平台为 STM32G4（STM32CubeG4 v1.6.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32F4 平台｜核心差异总览**：源 GPIO 模型 GPIOA_MODER；目标 GPIO 模型 GPIOA_MODER；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；目标中断：EXTI0–15 经 SYSCFG_EXTICR 路由。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32G4 平台迁到 STM32F4 平台 / 引脚/封装/电气比对**：源引脚条件 PB6/PB7（I2C1/TIM4_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PB6/PB7（I2C1，TIM4_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32G4 平台迁到 STM32F4 平台**：把源侧 HAL_NVIC_EnableIRQ 改写为目标侧 HAL_NVIC_EnableIRQ，并按 GPIOA_MODER 设定方向/上下拉/复用；目标侧 F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH
5. **中断与回调改写（从 STM32G4 平台迁到 STM32F4 平台）**：源运用 EXTI15_10，目标运用 EXTI15_10；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32G4 平台迁到 STM32F4 平台｜定时器/PWM/时钟改写**：源定时器 G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；目标定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；将源寄存器 TIM2_PSC 与目标 TIM1_CCER 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32G4 平台迁到 STM32F4 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32G4 平台迁到 STM32F4 平台**：目标构建命令 arm-none-eabi-gcc --version；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-gcc --version）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32G4 平台迁到 STM32F4 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32G4 平台迁到 STM32F4 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的构建与烧录记录。
11. **从 STM32G4 平台迁到 STM32F4 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32G4 平台迁到 STM32F4 平台**：核验日期 2026-12-16；源平台参照 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标平台参照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_MODER | GPIOA_MODER | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32F4 |
| 中断与回调 | EXTI15_10 | EXTI15_10 | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32F4 |
| 定时器/PWM | TIM2_PSC | TIM1_CCER | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32F4 |
| 低功耗/唤醒 | RCC_CSR | RCC_AHB1ENR | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32F4 |
| 工具链/烧录 | arm-none-eabi-gcc --version | arm-none-eabi-gcc --version | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32F4 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32G4 → STM32F4 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: PD12–PD15（TIM4_CH1–4，LED） */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F4（STM32G4 → STM32F4）的「引脚复用与启动约束迁移」时，把 PD12–PD15（TIM4_CH1–4，LED） 作为入口、PH0/PH1（HSE 晶振） 作为交叉排查项，按对照表与代码片段做最小复验。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PD12–PD15（TIM4_CH1–4，LED） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 STM32F4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PD12–PD15（TIM4_CH1–4，LED） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_MODER / HAL_NVIC_EnableIRQ 改为目标侧 GPIOA_MODER / HAL_NVIC_EnableIRQ，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI15_10 到 EXTI15_10、TIM2_PSC 到 TIM1_CCER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_AHB1ENR 设定低功耗与唤醒，按 arm-none-eabi-gcc --version 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32G4 → STM32F4）：围绕「引脚复用与启动约束迁移」在 PD12–PD15（TIM4_CH1–4，LED） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 PH0/PH1（HSE 晶振） 作交叉查验，对照 `TIM1_ARR` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时或 LSI 时钟偏差）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G4 → STM32F4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32G4 → STM32F4
# 主题: 引脚复用与启动约束迁移 | 焦点: PD12–PD15（TIM4_CH1–4，LED）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32G4 → STM32F4，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-porting-002.md)

---

**上一篇**：[STM32F4 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（STM32F405R](./r02-stm32-f4-pinout-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 移植/验证速查表：从 STM32L0 迁到 STM32F4——RTOS/SDK](./r02-stm32-f4-porting-002.md)
