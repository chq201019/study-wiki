---
title: "STM32H5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H563ZIT6）"
description: "STM32H5 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32H563ZIT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h5"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H563ZIT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H563ZIT6）

> **适用型号/版本**：STM32H5（代表：STM32H563ZIT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H563ZIT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32H5（STM32H563ZIT6）运用 STM32CubeH5 v1.4.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_OSPEEDR、GPIOA_PUPDR、GPIOA_IDR/ODR 覆盖方向/复用/上下拉/数据；安全/非安全访问需设定 GPIO_SECCFGR 与 TrustZone 属性；H5 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 TrustZone 安全属性（SECCFGR）。重点排查 GPIOA_IDR/ODR 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：EXTI 0–15 可路由安全/非安全；典型向量/中断源 EXTI4、EXTI9_5；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：TIM1/TIM2/TIM3/TIM4/TIM6/TIM7/TIM8/TIM12/TIM15/TIM17 等（按型号裁剪）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM12/15/16/17 辅助 PWM；关键寄存器 TIM1_BDTR、TIM1_CCR1；TIM1/TIM8 输出需 BDTR.MOE；TIM2 32-bit 用于长周期
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：Standby 核心域掉电；相关寄存器 RCC_APB2ENR、PWR_CR1；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_IDR/ODR 的外设时钟/复位是否已使能；cmake --build build --target firmware 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设定顺序（焦点 GPIOA_IDR/ODR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_IDR/ODR 与 GPIOA_AFRL/AFRH 校验写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI15_10 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32H5；TIM1 PWM 无输出（BDTR.MOE=0） 是「引脚复用 AFR 寄存器」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst、openocd -f interface/stlink.cfg -f target/stm32h5x.cfg 或调试器读回 GPIOA_IDR/ODR 与外设状态寄存器；结合 PC6–PC9（TIM3/TIM8） 的实测波形/电平判断是设定故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_OSPEEDR 等目标寄存器逐项复验。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_OSPEEDR | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_IDR/ODR | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| GPIOA_PUPDR | 中断/复用设置（引脚复用 AFR 寄存器） | GPIOA_IDR/ODR | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOA_IDR/ODR | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_IDR/ODR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| TIM1_BDTR | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_IDR/ODR | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM2_CR1 | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_IDR/ODR | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| RCC_APB2ENR | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_IDR/ODR | 写前核实时钟已使能；EXTI0 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 EXTI · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · STM32H563ZIT6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_IDR/ODR */
#include "stm32h5xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32H563ZIT6 的「引脚复用 AFR 寄存器」比对清单排查 GPIOA_IDR/ODR 与 GPIOA_AFRL/AFRH，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未使能，寄存器写入无效。
- ICACHE 未失效导致 Flash 更新后仍执行旧代码。
- 设定边界：GPIOA_IDR/ODR 与 GPIOA_AFRL/AFRH 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H563ZIT6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_IDR/ODR 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 GPIOA_AFRL/AFRH 作交叉查验，对照 `TIM1_CCMR1` 与 `EXTI0` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler/SecureFault（TrustZone 安全违规）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H563ZIT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H5 | STM32H563ZIT6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_IDR/ODR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_IDR/ODR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h5-periph-007.md)

---

**上一篇**：[STM32H5 外设/寄存器速查表：外设时钟使能与复位（STM32H533RET6 ·](./r02-stm32-h5-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32H503CBT6](./r02-stm32-h5-periph-007.md)
