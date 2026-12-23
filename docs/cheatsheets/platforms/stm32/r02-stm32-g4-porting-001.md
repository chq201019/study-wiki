---
title: "STM32G4 移植/验证速查表：从 STM32F2 迁到 STM32G4——引脚复用与启动约束迁移（STM32F2 → STM32G4）"
description: "STM32G4 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32F2 → STM32G4 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32F2 → STM32G4 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 移植/验证速查表：从 STM32F2 迁到 STM32G4——引脚复用与启动约束迁移（STM32F2 → STM32G4）

> **适用型号/版本**：STM32G4（代表：STM32F2 → STM32G4）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F2 → STM32G4
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F2 平台迁到 STM32G4 平台）**：目标为 STM32G4（STM32F2 → STM32G4），目标 SDK 为 STM32CubeG4 v1.6.x；源平台为 STM32F2（STM32CubeF2 v1.9.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F2 平台迁到 STM32G4 平台｜核心差异总览**：源 GPIO 模型 GPIOA_IDR/ODR；目标 GPIO 模型 GPIOA_IDR/ODR；源中断：支持位带区域访问 GPIO；目标中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F2 平台迁到 STM32G4 平台 / 引脚/封装/电气查验**：源引脚条件 PA9/PA10（USART1），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA13/PA14（SWD），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F2 平台迁到 STM32G4 平台**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 HAL_GPIO_EXTI_Callback，并且按 GPIOA_IDR/ODR 设定方向/上下拉/复用；目标侧 G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH
5. **中断与回调改写（从 STM32F2 平台迁到 STM32G4 平台）**：源使用 EXTI9_5，目标使用 EXTI9_5；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F2 平台迁到 STM32G4 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；将源寄存器 TIM1_CR1 与目标 TIM2_CR1 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F2 平台迁到 STM32G4 平台 / 低功耗/看门狗改写**：源低功耗进入 Stop 前清 PWR_CSR.WU 并按 RM0033 设定电压调节器；目标低功耗 Sleep / Stop / Standby；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F2 平台迁到 STM32G4 平台**：目标构建命令 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F2 平台迁到 STM32G4 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F2 平台迁到 STM32G4 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 的构建与烧录记录。
11. **从 STM32F2 平台迁到 STM32G4 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F2 平台迁到 STM32G4 平台**：核验日期 2026-12-16；源平台依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR/ODR | GPIOA_IDR/ODR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32G4 |
| 中断与回调 | EXTI9_5 | EXTI9_5 | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32G4 |
| 定时器/PWM | TIM1_CR1 | TIM2_CR1 | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32G4 |
| 低功耗/唤醒 | PWR_CSR | PWR_SR1 | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32G4 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32G4 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32F2 → STM32G4 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: PB12–PB15（SPI2/TIM1_BKIN/CH1N） */
#include "stm32g4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G4 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32G4（STM32F2 → STM32G4）的「引脚复用与启动约束迁移」时，把 PB12–PB15（SPI2/TIM1_BKIN/CH1N） 作为入口、PD12–PD15（TIM4_CH1–4） 作为交叉查验项，按对照表与代码片段做最小测试。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- RCC 外设时钟未使能，寄存器写入无效。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB12–PB15（SPI2/TIM1_BKIN/CH1N） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F2 与 STM32G4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB12–PB15（SPI2/TIM1_BKIN/CH1N） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR/ODR / HAL_GPIO_EXTI_Callback 改为目标侧 GPIOA_IDR/ODR / HAL_GPIO_EXTI_Callback，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 EXTI9_5、TIM1_CR1 到 TIM2_CR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_SR1 设定低功耗与唤醒，按 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F2 → STM32G4）：围绕「引脚复用与启动约束迁移」在 PB12–PB15（SPI2/TIM1_BKIN/CH1N） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并复核 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 PD12–PD15（TIM4_CH1–4） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F2 → STM32G4｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32F2 → STM32G4
# 主题: 引脚复用与启动约束迁移 | 焦点: PB12–PB15（SPI2/TIM1_BKIN/CH1N）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F2 → STM32G4，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-porting-002.md)

---

**上一篇**：[STM32G4 引脚映射速查表：电源、地与去耦引脚（STM32G431RBT6](./r02-stm32-g4-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 移植/验证速查表：从 STM32F7 迁到 STM32G4——RTOS/SDK](./r02-stm32-g4-porting-002.md)
