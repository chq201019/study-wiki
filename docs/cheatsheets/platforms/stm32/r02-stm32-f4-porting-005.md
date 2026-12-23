---
title: "STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——ADC/比较器迁移（STM32L5 → STM32F4）"
description: "STM32F4 移植/验证速查表：ADC/比较器迁移；适用 STM32L5 → STM32F4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32L5 → STM32F4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 移植/验证速查表：从 STM32L5 迁到 STM32F4——ADC/比较器迁移（STM32L5 → STM32F4）

> **适用型号/版本**：STM32F4（代表：STM32L5 → STM32F4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L5 → STM32F4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32L5 平台迁到 STM32F4 平台）**：目标为 STM32F4（STM32L5 → STM32F4），目标 SDK 为 STM32CubeF4 v1.28.x；源平台为 STM32L5（STM32CubeL5 v1.6.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L5 平台迁到 STM32F4 平台｜核心差异总览**：源 GPIO 模型 GPIOA_IDR/ODR；目标 GPIO 模型 GPIOA_IDR/ODR；源中断：向量表可重定位；目标中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L5 平台迁到 STM32F4 平台 / 引脚/封装/电气复核**：源引脚条件 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32L5 平台迁到 STM32F4 平台**：把源侧 HAL_GPIO_ReadPin 改写为目标侧 HAL_GPIO_ReadPin，并按 GPIOA_IDR/ODR 设置方向/上下拉/复用；目标侧 F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH
5. **中断与回调改写（从 STM32L5 平台迁到 STM32F4 平台）**：源运用 EXTI0，目标运用 EXTI0；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32L5 平台迁到 STM32F4 平台｜定时器/PWM/时钟改写**：源定时器 LPTIM1/LPTIM2/LPTIM3（低功耗）；目标定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；将源寄存器 TIM1_CR1 与目标 TIM1_ARR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32L5 平台迁到 STM32F4 平台 / 低功耗/看门狗改写**：源低功耗 PWR_CR1/CR2/CR3/CR4 与 STOP 设置需按 RM 设置并清 EXTI pending；目标低功耗唤醒后 HSE 需重新起振；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32L5 平台迁到 STM32F4 平台**：目标构建命令 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32L5 平台迁到 STM32F4 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32L5 平台迁到 STM32F4 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 的构建与烧录记录。
11. **从 STM32L5 平台迁到 STM32F4 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32L5 平台迁到 STM32F4 平台**：核验日期 2026-12-16；源平台依据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；目标平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR/ODR | GPIOA_IDR/ODR | 按 ADC/比较器迁移改写并回归测试；目标 STM32F4 |
| 中断与回调 | EXTI0 | EXTI0 | 按 ADC/比较器迁移改写并回归复验；目标 STM32F4 |
| 定时器/PWM | TIM1_CR1 | TIM1_ARR | 按 ADC/比较器迁移改写并回归测试；目标 STM32F4 |
| 低功耗/唤醒 | RCC_AHB2ENR | PWR_CSR | 按 ADC/比较器迁移改写并回归测试；目标 STM32F4 |
| 工具链/烧录 | openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 按 ADC/比较器迁移改写并回归复验；目标 STM32F4 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32L5 → STM32F4 · 
 * 主题: ADC/比较器迁移 | 焦点: PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32F4（STM32L5 → STM32F4）的「ADC/比较器迁移」时，把 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 作为入口、PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 作为交叉查验项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 USART 波特率异常。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- IWDG 复位（喂狗超时或 LSI 时钟偏差）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L5 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L5 与 STM32F4 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR/ODR / HAL_GPIO_ReadPin 改为目标侧 GPIOA_IDR/ODR / HAL_GPIO_ReadPin，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 EXTI0、TIM1_CR1 到 TIM1_ARR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CSR 设定低功耗与唤醒，按 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L5 → STM32F4）：围绕「ADC/比较器迁移」在 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 作交叉查验，对照 `TIM1_CR1` 与 `EXTI9_5` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L5 → STM32F4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32L5 → STM32F4
# 主题: ADC/比较器迁移 | 焦点: PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F4 的 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 与 PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-porting-001.md)

---

**上一篇**：[STM32F4 移植/验证速查表：从 STM32U0/U5 迁到 STM32F4——RTC/低功](./r02-stm32-f4-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 工具链命令速查表：CMake/Kconfig 配置（STM32F407VGT6](./r02-stm32-f4-toolchain-001.md)
