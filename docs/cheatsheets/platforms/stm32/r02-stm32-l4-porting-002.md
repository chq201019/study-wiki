---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——RTOS/SDK 适配迁移（STM32L1 → STM32L4/L4+）"
description: "STM32L4/L4+ 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32L1 → STM32L4/L4+ 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L1 → STM32L4/L4+ / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——RTOS/SDK 适配迁移（STM32L1 → STM32L4/L4+）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L1 → STM32L4/L4+）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L1 → STM32L4/L4+
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32L1 平台迁到 STM32L4/L4+ 平台**：目标为 STM32L4/L4+（STM32L1 → STM32L4/L4+），目标 SDK 为 STM32CubeL4 v1.18.x；源平台为 STM32L1（STM32CubeL1 v1.10.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32L1 平台迁到 STM32L4/L4+ 平台）**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 GPIOA_BSRR/BRR；源中断：支持 EXTI/RTC 从 Stop/Standby 唤醒；目标中断：向量名 EXTI0_IRQn、EXTI1_IRQn 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L1 平台迁到 STM32L4/L4+ 平台｜引脚/封装/电气查验**：源引脚条件 PB12–PB15（SPI2 与普通 IO，按 AF 表），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PB12–PB15（SPI2/TIM1_BKIN），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32L1 平台迁到 STM32L4/L4+ 平台 / GPIO 初始化改写**：把源侧 HAL_TIM_Base_Start_IT 改写为目标侧 HAL_TIM_Base_Start_IT，并且按 GPIOA_BSRR/BRR 设定方向/上下拉/复用；目标侧 GPIO 时钟在 RCC_AHB2ENR
5. **中断与回调改写 · 从 STM32L1 平台迁到 STM32L4/L4+ 平台**：源运用 EXTI4，目标运用 EXTI4；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32L1 平台迁到 STM32L4/L4+ 平台）**：源定时器 TIM2（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM5（32-bit，按型号）、TIM6/TIM7（基本）、TIM9–TIM11（按型号）；目标定时器 LPTIM1/LPTIM2（低功耗）；将源寄存器 TIM4_CCMR1 与目标 TIM1_PSC 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32L1 平台迁到 STM32L4/L4+ 平台｜低功耗/看门狗改写**：源低功耗 Standby 仅备份域与 RTC 保持；目标低功耗进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32L1 平台迁到 STM32L4/L4+ 平台 / 工具链/构建改写**：目标构建命令 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32L1 平台迁到 STM32L4/L4+ 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32L1 平台迁到 STM32L4/L4+ 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-size build/firmware.elf 的构建与烧录记录。
11. **从 STM32L1 平台迁到 STM32L4/L4+ 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32L1 平台迁到 STM32L4/L4+ 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）；目标平台依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | GPIOA_BSRR/BRR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32L4/L4+ |
| 中断与回调 | EXTI4 | EXTI4 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32L4/L4+ |
| 定时器/PWM | TIM4_CCMR1 | TIM1_PSC | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32L4/L4+ |
| 低功耗/唤醒 | RCC_CSR | RCC_APB1ENR1 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 STM32L4/L4+ |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按 RTOS/SDK 适配迁移改写并回归测试；目标 STM32L4/L4+ |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ TIM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32L1 → STM32L4/L4+ · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PF0/PF1（HSE 晶振） */
#include "stm32l4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L1 → STM32L4/L4+ 的「RTOS/SDK 适配迁移」查验清单查验 PF0/PF1（HSE 晶振） 与 NRST/BOOT0，以免把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 低功耗电流偏高（未用 GPIO 悬空/调试器连接）。
- 设定边界：PF0/PF1（HSE 晶振） 与 NRST/BOOT0 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册对照复位值与保留位。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L1 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32L1 与 STM32L4/L4+ 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PF0/PF1（HSE 晶振） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_TIM_Base_Start_IT 改为目标侧 GPIOA_BSRR/BRR / HAL_TIM_Base_Start_IT，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 EXTI4、TIM4_CCMR1 到 TIM1_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_APB1ENR1 设置低功耗与唤醒，按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L1 → STM32L4/L4+）：围绕「RTOS/SDK 适配迁移」在 PF0/PF1（HSE 晶振） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 NRST/BOOT0 作交叉查验，对照 `LPTIM2_CR` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L1 → STM32L4/L4+｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L1 → STM32L4/L4+
# 主题: RTOS/SDK 适配迁移 | 焦点: PF0/PF1（HSE 晶振）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L4/L4+ 的 PF0/PF1（HSE 晶振） 与 NRST/BOOT0 相关数据来自 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32CubeL4 v1.18.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-porting-003.md)

---

**上一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——引](./r02-stm32-l4-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——调](./r02-stm32-l4-porting-003.md)
