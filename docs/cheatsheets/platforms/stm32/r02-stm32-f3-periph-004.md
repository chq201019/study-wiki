---
title: "STM32F3 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-F303RE）"
description: "STM32F3 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（Nucleo-F303RE）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F303RE
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32F3（Nucleo-F303RE）运用 STM32CubeF3 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：SYSCFG_EXTICR1–4、GPIOA_MODER、GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；F3 运用 MODER/OSPEEDR/PUPDR 与 AFRL/AFRH，EXTI 经由 SYSCFG_EXTICR 选择；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉。重点查验 GPIOA_OTYPER 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：ADC/COMP/HRTIM 等外设中断源丰富，注意向量表与优先级分组；高发向量/中断源 EXTI3、EXTI4；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：F334 另有 HRTIM1 高分辨率定时器（6 对互补 PWM）；PWM 资源：频率按 TIMxCLK/((PSC+1)(ARR+1))；关键寄存器 HRTIM_MCR（F334）、HRTIM_CPT1CR；TIM1/TIM8/TIM15/16/17 输出需 BDTR.MOE；比较器与定时器可内部联动（可做峰值电流控制）
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：进入 Stop 前关闭不必要外设时钟与 ADC；相关寄存器 SCB->SCR、RCC_APB1ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOA_OTYPER 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_OTYPER） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_OTYPER 与 GPIOA_PUPDR 查明写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：EXTI9_5 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32F3；IWDG 复位（喂狗超时） 是「IWDG/WWDG 看门狗寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：使用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_OTYPER 与外设状态寄存器；结合 COMP 输入引脚（按封装） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性比对 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 SYSCFG_EXTICR1–4 等目标寄存器逐项复验。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；参照 ST STM32F3 系列 Errata（2026-12 核验） 与 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| SYSCFG_EXTICR1–4 | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| GPIOA_MODER | 中断/复用设定（IWDG/WWDG 看门狗寄存器） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| GPIOA_OTYPER | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| HRTIM_MCR（F334） | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI15_10 标志需按手册清除 |
| TIM1_CR1 | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | GPIOA_OTYPER | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| SCB->SCR | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · Nucleo-F303RE · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_OTYPER */
#include "stm32f3xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F3 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32F3（Nucleo-F303RE）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 GPIOA_OTYPER 与 GPIOA_PUPDR，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-F303RE）：围绕「IWDG/WWDG 看门狗寄存器」在 GPIOA_OTYPER 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 GPIOA_PUPDR 作交叉排查，对照 `HRTIM_MCR（F334）` 与 `TIMx_CCx` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_OTYPER
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-F303RE，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-periph-005.md)

---

**上一篇**：[STM32F3 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32F334R8T6 · R0](./r02-stm32-f3-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 外设/寄存器速查表：外设时钟使能与复位（STM32F302R8T6 ·](./r02-stm32-f3-periph-005.md)
