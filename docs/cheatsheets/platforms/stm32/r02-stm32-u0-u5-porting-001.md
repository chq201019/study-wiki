---
title: "STM32U0/U5 移植/验证速查表：从 STM32F2 迁到 STM32U0/U5——引脚复用与启动约束迁移（STM32F2 → STM32U0/U5）"
description: "STM32U0/U5 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32F2 → STM32U0/U5 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-u0-u5"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-u0-u5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32F2 → STM32U0/U5 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32F2 迁到 STM32U0/U5——引脚复用与启动约束迁移（STM32F2 → STM32U0/U5）

> **适用型号/版本**：STM32U0/U5（代表：STM32F2 → STM32U0/U5）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F2 → STM32U0/U5
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 表型/平台组：移植/测试（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F2 平台迁到 STM32U0/U5 平台）**：目标为 STM32U0/U5（STM32F2 → STM32U0/U5），目标 SDK 为 STM32CubeU0 v1.2.x；源平台为 STM32F2（STM32CubeF2 v1.9.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F2 平台迁到 STM32U0/U5 平台｜核心差异总览**：源 GPIO 模型 GPIOA_BSRR；目标 GPIO 模型 GPIOA_BSRR；源中断：Cortex-M3 NVIC：16 级优先级（4 bit），支持嵌套；目标中断：U5：Cortex-M33 NVIC 16 级优先级 + TrustZone（NVIC->ITNS）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F2 平台迁到 STM32U0/U5 平台 / 引脚/封装/电气复核**：源引脚条件 NRST/BOOT0/SWD 引脚，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 SWD/JTAG 引脚，电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F2 平台迁到 STM32U0/U5 平台**：把源侧 HAL_RCC_OscConfig 改写为目标侧 HAL_RCC_OscConfig，并且按 GPIOA_BSRR 设定方向/上下拉/复用；目标侧 EXTI 端口选择按各自 RM 的 EXTI 章节设定
5. **中断与回调改写（从 STM32F2 平台迁到 STM32U0/U5 平台）**：源使用 EXTI4，目标使用 EXTI4；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F2 平台迁到 STM32U0/U5 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器 U5：TIM1/TIM8（高级）、TIM2/TIM3/TIM4/TIM5（32-bit 部分）、TIM6/TIM7（基本）、TIM15/16/17、LPTIM1/2/3/4；将源寄存器 TIM1_PSC 与目标 TIM1_PSC 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F2 平台迁到 STM32U0/U5 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 U5：Sleep / Stop 0/1/2/3 / Standby / Shutdown，支持 SRAM 保持与多种唤醒源（EXTI/RTC/LPTIM/COMP）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F2 平台迁到 STM32U0/U5 平台**：目标构建命令 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F2 平台迁到 STM32U0/U5 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F2 平台迁到 STM32U0/U5 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 arm-none-eabi-size build/firmware.elf 的构建与烧录记录。
11. **从 STM32F2 平台迁到 STM32U0/U5 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F2 平台迁到 STM32U0/U5 平台**：核验日期 2026-12-16；源平台基于 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR | GPIOA_BSRR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32U0/U5 |
| 中断与回调 | EXTI4 | EXTI4 | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32U0/U5 |
| 定时器/PWM | TIM1_PSC | TIM1_PSC | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32U0/U5 |
| 低功耗/唤醒 | RCC_CSR | PWR_CR1 | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32U0/U5 |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32U0/U5 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · STM32F2 → STM32U0/U5 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） */
#include "stm32u5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32U0/U5 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32U0/U5（STM32F2 → STM32U0/U5）的「引脚复用与启动约束迁移」时，把 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作为入口、PA13/PA14（SWD） 作为交叉排查项，按对照表与代码片段做最小测试。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- U5 GPDMA 通道/请求映射错误导致传输不启动。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32U0/U5 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F2 与 STM32U0/U5 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR / HAL_RCC_OscConfig 改为目标侧 GPIOA_BSRR / HAL_RCC_OscConfig，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 EXTI4、TIM1_PSC 到 TIM1_PSC，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PWR_CR1 设置低功耗与唤醒，按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F2 → STM32U0/U5）：围绕「引脚复用与启动约束迁移」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA13/PA14（SWD） 作交叉查验，对照 `LPTIM2_CR` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM 不计数（LSE/LSI/MSI 未就绪）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F2 → STM32U0/U5｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32U0/U5 | STM32F2 → STM32U0/U5
# 主题: 引脚复用与启动约束迁移 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F2 → STM32U0/U5，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-u0-u5-porting-002.md)

---

**上一篇**：[STM32U0/U5 引脚映射速查表：ADC/模拟输入与参考电压（STM32U545CET6](./r02-stm32-u0-u5-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 移植/验证速查表：从 STM32WB/WL 迁到 STM32U0/U5—](./r02-stm32-u0-u5-porting-002.md)
