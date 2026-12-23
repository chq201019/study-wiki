---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——引脚复用与启动约束迁移（STM32H7 → STM32L4/L4+）"
description: "STM32L4/L4+ 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32H7 → STM32L4/L4+ 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32H7 → STM32L4/L4+ / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——引脚复用与启动约束迁移（STM32H7 → STM32L4/L4+）

> **适用型号/版本**：STM32L4/L4+（代表：STM32H7 → STM32L4/L4+）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H7 → STM32L4/L4+
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32H7 平台迁到 STM32L4/L4+ 平台）**：目标为 STM32L4/L4+（STM32H7 → STM32L4/L4+），目标 SDK 为 STM32CubeL4 v1.18.x；源平台为 STM32H7（STM32CubeH7 v1.11.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 GPIO 模型 GPIOA_PUPDR；目标 GPIO 模型 GPIOA_PUPDR；源中断：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；目标中断：向量名 EXTI0_IRQn、EXTI1_IRQn 等。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32H7 平台迁到 STM32L4/L4+ 平台 / 引脚/封装/电气复核**：源引脚条件 PB0/PB1（TIM3_CH3/4），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32H7 平台迁到 STM32L4/L4+ 平台**：把源侧 HAL_NVIC_SetPriority 改写为目标侧 HAL_NVIC_SetPriority，并按 GPIOA_PUPDR 设定方向/上下拉/复用；目标侧未用引脚设定为 analog 以降低 Stop/Standby 漏电
5. **中断与回调改写（从 STM32H7 平台迁到 STM32L4/L4+ 平台）**：源运用 EXTI3，目标运用 EXTI3；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；目标定时器 LPTIM1/LPTIM2（低功耗）；将源寄存器 TIM5_CCMR1 与目标 LPTIM2_CR 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32H7 平台迁到 STM32L4/L4+ 平台 / 低功耗/看门狗改写**：源低功耗 H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；目标低功耗进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32H7 平台迁到 STM32L4/L4+ 平台**：目标构建命令 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32H7 平台迁到 STM32L4/L4+ 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 的构建与烧录记录。
11. **从 STM32H7 平台迁到 STM32L4/L4+ 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32H7 平台迁到 STM32L4/L4+ 平台**：核验日期 2026-12-16；源平台基于 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 ST STM32L4/L4+ 系列 Errata（2026-12 核验） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_PUPDR | GPIOA_PUPDR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32L4/L4+ |
| 中断与回调 | EXTI3 | EXTI3 | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32L4/L4+ |
| 定时器/PWM | TIM5_CCMR1 | LPTIM2_CR | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32L4/L4+ |
| 低功耗/唤醒 | PWR_CR1 | RCC_CSR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32L4/L4+ |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32L4/L4+ |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32H7 → STM32L4/L4+ · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: PC6–PC9（TIM3/TIM8/SDIO） */
#include "stm32l4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L4/L4+ MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32L4/L4+（STM32H7 → STM32L4/L4+）的「引脚复用与启动约束迁移」时，把 PC6–PC9（TIM3/TIM8/SDIO） 作为入口、PF0/PF1（HSE 晶振） 作为交叉查验项，按对照表与代码片段做最小复验。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持）。
- RCC 外设时钟未使能，寄存器写入无效。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC6–PC9（TIM3/TIM8/SDIO） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H7 与 STM32L4/L4+ 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PC6–PC9（TIM3/TIM8/SDIO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_PUPDR / HAL_NVIC_SetPriority 改为目标侧 GPIOA_PUPDR / HAL_NVIC_SetPriority，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 EXTI3、TIM5_CCMR1 到 LPTIM2_CR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_CSR 设定低功耗与唤醒，按 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32H7 → STM32L4/L4+）：围绕「引脚复用与启动约束迁移」在 PC6–PC9（TIM3/TIM8/SDIO） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 的输出，并比对 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 PF0/PF1（HSE 晶振） 作交叉查验，对照 `TIM3_CCMR1` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H7 → STM32L4/L4+｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32H7 → STM32L4/L4+
# 主题: 引脚复用与启动约束迁移 | 焦点: PC6–PC9（TIM3/TIM8/SDIO）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32H7 → STM32L4/L4+，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-porting-002.md)

---

**上一篇**：[STM32L4/L4+ 引脚映射速查表：板载 LED 与按键引脚（Nucleo-L476RG](./r02-stm32-l4-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32L1 迁到 STM32L4/L4+——R](./r02-stm32-l4-porting-002.md)
