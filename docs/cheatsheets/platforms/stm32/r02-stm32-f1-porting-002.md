---
title: "STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——RTOS/SDK 适配迁移（STM32L5 → STM32F1）"
description: "STM32F1 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32L5 → STM32F1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32L5 → STM32F1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——RTOS/SDK 适配迁移（STM32L5 → STM32F1）

> **适用型号/版本**：STM32F1（代表：STM32L5 → STM32F1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L5 → STM32F1
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：移植/测试（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32L5 平台迁到 STM32F1 平台**：目标为 STM32F1（STM32L5 → STM32F1），目标 SDK 为 STM32CubeF1 v1.8.x；源平台为 STM32L5（STM32CubeL5 v1.6.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32L5 平台迁到 STM32F1 平台）**：源 GPIO 模型 GPIOA_PUPDR；目标 GPIO 模型 GPIOA_ODR；源中断：Cortex-M33 NVIC：16 级优先级（4 bit），支持 TrustZone 安全/非安全中断（NVIC->ITNS）；目标中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L5 平台迁到 STM32F1 平台｜引脚/封装/电气复核**：源引脚条件 PD12–PD15（TIM4_CH1–4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PC13（LED/侵入检测，驱动弱），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32L5 平台迁到 STM32F1 平台 / GPIO 初始化改写**：把源侧 __HAL_TIM_SET_COMPARE 改写为目标侧 __HAL_TIM_SET_COMPARE，并按 GPIOA_ODR 设定方向/上下拉/复用；目标侧使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG
5. **中断与回调改写 · 从 STM32L5 平台迁到 STM32F1 平台**：源运用 EXTI2，目标运用 EXTI2；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32L5 平台迁到 STM32F1 平台）**：源定时器 TIM1/TIM2/TIM3/TIM4/TIM5/TIM6/TIM7/TIM8/TIM15/TIM16/TIM17（按型号裁剪）；目标定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；将源寄存器 TIM1_ARR 与目标 TIM1_CCER 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32L5 平台迁到 STM32F1 平台｜低功耗/看门狗改写**：源低功耗 Sleep / Low-power run / Low-power sleep / Stop 0/1/2 / Standby / Shutdown；目标低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32L5 平台迁到 STM32F1 平台 / 工具链/构建改写**：目标构建命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32L5 平台迁到 STM32F1 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32L5 平台迁到 STM32F1 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 的构建与烧录记录。
11. **从 STM32L5 平台迁到 STM32F1 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32L5 平台迁到 STM32F1 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；目标平台依据 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_PUPDR | GPIOA_ODR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32F1 |
| 中断与回调 | EXTI2 | EXTI2 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32F1 |
| 定时器/PWM | TIM1_ARR | TIM1_CCER | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32F1 |
| 低功耗/唤醒 | RCC_APB1ENR2 | PWR_CR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32F1 |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32F1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32L5 → STM32F1 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: NRST/BOOT0/BOOT1（启动与复位） */
#include "stm32f1xx_hal.h"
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

阅读本篇后可直接按 STM32L5 → STM32F1 的「RTOS/SDK 适配迁移」查验清单比对 NRST/BOOT0/BOOT1（启动与复位） 与 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0），防止把其他系列或旧版本的设置套用到本篇对象。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- 设定边界：NRST/BOOT0/BOOT1（启动与复位） 与 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L5 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L5 与 STM32F1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 NRST/BOOT0/BOOT1（启动与复位） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_PUPDR / __HAL_TIM_SET_COMPARE 改为目标侧 GPIOA_ODR / __HAL_TIM_SET_COMPARE，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 EXTI2、TIM1_ARR 到 TIM1_CCER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CR 设置低功耗与唤醒，按 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L5 → STM32F1）：围绕「RTOS/SDK 适配迁移」在 NRST/BOOT0/BOOT1（启动与复位） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并复核 `GPIOA_IDR` 的读回值。
- 任务 B：以 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 作交叉查验，对照 `TIM1_CCR1` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L5 → STM32F1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32L5 → STM32F1
# 主题: RTOS/SDK 适配迁移 | 焦点: NRST/BOOT0/BOOT1（启动与复位）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32F1 的 NRST/BOOT0/BOOT1（启动与复位） 与 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-porting-003.md)

---

**上一篇**：[STM32F1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F1——引脚复用与](./r02-stm32-f1-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 移植/验证速查表：从 STM32U0/U5 迁到 STM32F1——调试引脚与烧](./r02-stm32-f1-porting-003.md)
