---
title: "STM32F1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F1——引脚复用与启动约束迁移（STM32L4/L4+ → STM32F1）"
description: "STM32F1 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32L4/L4+ → STM32F1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32L4/L4+ → STM32F1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F1——引脚复用与启动约束迁移（STM32L4/L4+ → STM32F1）

> **适用型号/版本**：STM32F1（代表：STM32L4/L4+ → STM32F1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4/L4+ → STM32F1
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：移植/复验（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32L4/L4+ 平台迁到 STM32F1 平台）**：目标为 STM32F1（STM32L4/L4+ → STM32F1），目标 SDK 为 STM32CubeF1 v1.8.x；源平台为 STM32L4/L4+（STM32CubeL4 v1.18.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 STM32F1 平台｜核心差异总览**：源 GPIO 模型 GPIOA_OSPEEDR；目标 GPIO 模型 GPIOA_IDR；源中断：EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；目标中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L4/L4+ 平台迁到 STM32F1 平台 / 引脚/封装/电气复核**：源引脚条件 PF0/PF1（HSE 晶振），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PC14/PC15（OSC32 晶振），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32L4/L4+ 平台迁到 STM32F1 平台**：把源侧 HAL_PWR_EnterSLEEPMode 改写为目标侧 HAL_PWR_EnterSLEEPMode，并且按 GPIOA_IDR 设定方向/上下拉/复用；目标侧 F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口
5. **中断与回调改写（从 STM32L4/L4+ 平台迁到 STM32F1 平台）**：源运用 EXTI3，目标运用 EXTI3；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32L4/L4+ 平台迁到 STM32F1 平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；目标定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；将源寄存器 TIM1_BDTR 与目标 TIM1_CCMR1 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32L4/L4+ 平台迁到 STM32F1 平台 / 低功耗/看门狗改写**：源低功耗 Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；目标低功耗 Standby 最低功耗，退出复位；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32L4/L4+ 平台迁到 STM32F1 平台**：目标构建命令 cmake --build build --target firmware；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32L4/L4+ 平台迁到 STM32F1 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32L4/L4+ 平台迁到 STM32F1 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的构建与烧录记录。
11. **从 STM32L4/L4+ 平台迁到 STM32F1 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32L4/L4+ 平台迁到 STM32F1 平台**：核验日期 2026-12-16；源平台基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_OSPEEDR | GPIOA_IDR | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32F1 |
| 中断与回调 | EXTI3 | EXTI3 | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32F1 |
| 定时器/PWM | TIM1_BDTR | TIM1_CCMR1 | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32F1 |
| 低功耗/唤醒 | PWR_CR1 | RCC_AHBENR | 按引脚复用与启动约束迁移改写并回归测试；目标 STM32F1 |
| 工具链/烧录 | cmake --build build --target firmware | cmake --build build --target firmware | 按引脚复用与启动约束迁移改写并回归复验；目标 STM32F1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32L4/L4+ → STM32F1 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

处理 STM32F1（STM32L4/L4+ → STM32F1）的「引脚复用与启动约束迁移」时，把 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 作为入口、PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作为交叉排查项，按对照表与代码片段做最小复验。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 STM32F1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_OSPEEDR / HAL_PWR_EnterSLEEPMode 改为目标侧 GPIOA_IDR / HAL_PWR_EnterSLEEPMode，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI3 到 EXTI3、TIM1_BDTR 到 TIM1_CCMR1，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RCC_AHBENR 设置低功耗与唤醒，按 cmake --build build --target firmware 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L4/L4+ → STM32F1）：围绕「引脚复用与启动约束迁移」在 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_CRH` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作交叉排查，对照 `TIM1_ARR` 与 `TIMx_CCx` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4/L4+ → STM32F1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32L4/L4+ → STM32F1
# 主题: 引脚复用与启动约束迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L4/L4+ → STM32F1，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-porting-002.md)

---

**上一篇**：[STM32F1 引脚映射速查表：电源、地与去耦引脚（Nucleo-F103RB](./r02-stm32-f1-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 移植/验证速查表：从 STM32L5 迁到 STM32F1——RTOS/SDK](./r02-stm32-f1-porting-002.md)
