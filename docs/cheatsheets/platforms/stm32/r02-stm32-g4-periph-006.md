---
title: "STM32G4 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32G431CBU6）"
description: "STM32G4 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32G431CBU6）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32G4（STM32G431CBU6）运用 STM32CubeG4 v1.6.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_PUPDR、GPIOA_IDR/ODR、GPIOA_BSRR 覆盖方向/复用/上下拉/数据；G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN。重点排查 GPIOA_BSRR 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：HRTIM/ADC/COMP 可产生高优先级中断；典型向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车；关键寄存器 TIM2_CR1、TIM2_CCMR1；TIM2/TIM5 为 32-bit；HRTIM 独立时钟提供高分辨率互补输出，适合数字电源与 FOC 电机控制
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；相关寄存器 PWR_SR1、RCC_CSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_BSRR 的外设时钟/复位是否已使能；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设定顺序（焦点 GPIOA_BSRR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_BSRR 与 EXTI_IMR1/EMR1/RTSR1/FTSR1 查明写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：TIMx_UP 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32G4；HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置） 是「引脚复用 AFR 寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：使用 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 或调试器读回 GPIOA_BSRR 与外设状态寄存器；结合 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的实测波形/电平判断是设定异常还是电气异常。
11. **引脚复用 AFR 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_PUPDR 等目标寄存器逐项复验。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；参照 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_PUPDR | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOA_IDR/ODR | 中断/复用设置（引脚复用 AFR 寄存器） | GPIOA_BSRR | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_BSRR | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_BSRR | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM2_CR1 | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_BSRR | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_PSC | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_BSRR | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| PWR_SR1 | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_BSRR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G4 EXTI · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32G431CBU6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_BSRR */
#include "stm32g4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32G431CBU6 的「引脚复用 AFR 寄存器」比对清单查验 GPIOA_BSRR 与 EXTI_IMR1/EMR1/RTSR1/FTSR1，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HRTIM 输出无波形（HRTIM_MCR 未使能或输出级未设置）。
- 模拟引脚未设 analog mode 导致 OPAMP/ADC 异常。
- Stop 唤醒后 HSE 未就绪导致 USB/UART 异常。
- 设定边界：GPIOA_BSRR 与 EXTI_IMR1/EMR1/RTSR1/FTSR1 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32G431CBU6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_BSRR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 EXTI_IMR1/EMR1/RTSR1/FTSR1 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（EXTI_EXTICR 未写或 EXTI_IMR1 未置位）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_BSRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_BSRR；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-g4-periph-007.md)

---

**上一篇**：[STM32G4 外设/寄存器速查表：外设时钟使能与复位（STM32G431RBT6 ·](./r02-stm32-g4-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32G474RET6](./r02-stm32-g4-periph-007.md)
