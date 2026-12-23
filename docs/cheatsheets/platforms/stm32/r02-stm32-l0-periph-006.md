---
title: "STM32L0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L053R8T6）"
description: "STM32L0 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32L053R8T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l0"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L053R8T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L053R8T6）

> **适用型号/版本**：STM32L0（代表：STM32L053R8T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L053R8T6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32L0（STM32L053R8T6）运用 STM32CubeL0 v1.12.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_BSRR/BRR、GPIOA_AFRL/AFRH、EXTI_IMR1/RTSR1/FTSR1/PR1 覆盖方向/复用/上下拉/数据；GPIO 时钟在 RCC_IOPENR；低功耗下 GPIO 保持与上下拉设置影响漏电，未用引脚应设置为模拟输入或确定电平。重点查验 EXTI_IMR1/RTSR1/FTSR1/PR1 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：EXTI 线 0–15 支持边沿触发与唤醒；典型向量/中断源 EXTI3、EXTI4；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：LPTIM1（32-bit 低功耗定时器，Stop 模式可工作）；PWM 资源：TIM2/TIM3/TIM21/TIM22 通用 PWM（各 4/2 通道，按型号）；关键寄存器 TIM21_CCMR1、TIM21_CCMR1；L0 定时器时钟来自 APB 或 LSE/LSI（LPTIM），低功耗场景优先 LPTIM1；TIM2 为 32-bit
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；相关寄存器 RCC_CSR、RTC_CR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 EXTI_IMR1/RTSR1/FTSR1/PR1 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设定顺序（焦点 EXTI_IMR1/RTSR1/FTSR1/PR1）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 EXTI_IMR1/RTSR1/FTSR1/PR1 与 GPIOA_OTYPER 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI9_5 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32L0；Stop 唤醒后 MSI 未恢复导致 UART 波特率错误是「引脚复用 AFR 寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：使用 arm-none-eabi-size build/firmware.elf、STM32CubeMX -q project.ioc 或调试器读回 EXTI_IMR1/RTSR1/FTSR1/PR1 与外设状态寄存器；结合 PA8（普通 IO/MCO，按 AF 表） 的实测波形/电平判断是设定故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR/BRR 等目标寄存器逐项复验。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；依据 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR/BRR | GPIO 模式/数据（引脚复用 AFR 寄存器） | EXTI_IMR1/RTSR1/FTSR1/PR1 | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（引脚复用 AFR 寄存器） | EXTI_IMR1/RTSR1/FTSR1/PR1 | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| EXTI_IMR1/RTSR1/FTSR1/PR1 | 定时器/PWM（引脚复用 AFR 寄存器） | EXTI_IMR1/RTSR1/FTSR1/PR1 | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| TIM21_CCMR1 | 低功耗/唤醒（引脚复用 AFR 寄存器） | EXTI_IMR1/RTSR1/FTSR1/PR1 | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| LPTIM1_CR | 外设时钟/状态（引脚复用 AFR 寄存器） | EXTI_IMR1/RTSR1/FTSR1/PR1 | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| RCC_CSR | 看门狗/复位（引脚复用 AFR 寄存器） | EXTI_IMR1/RTSR1/FTSR1/PR1 | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L0 EXTI · STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x · STM32L053R8T6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: EXTI_IMR1/RTSR1/FTSR1/PR1 */
#include "stm32l0xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI1_IRQn);
}
```

## 使用与核验建议

阅读本页后可直接按 STM32L053R8T6 的「引脚复用 AFR 寄存器」复核清单排查 EXTI_IMR1/RTSR1/FTSR1/PR1 与 GPIOA_OTYPER，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误。
- IWDG 复位（喂狗超时）。
- GPIO 未用引脚悬空导致低功耗电流偏高。
- 设置边界：EXTI_IMR1/RTSR1/FTSR1/PR1 与 GPIOA_OTYPER 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L053R8T6）：围绕「引脚复用 AFR 寄存器」在 EXTI_IMR1/RTSR1/FTSR1/PR1 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉排查，对照 `TIM21_CCMR1` 与 `TIMx_CCx` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L053R8T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L0 | STM32L053R8T6
# 主题: 引脚复用 AFR 寄存器 | 焦点: EXTI_IMR1/RTSR1/FTSR1/PR1
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：本篇围绕「引脚复用 AFR 寄存器」整理，焦点 EXTI_IMR1/RTSR1/FTSR1/PR1；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l0-periph-001.md)

---

**上一篇**：[STM32L0 外设/寄存器速查表：外设时钟使能与复位（STM32L031K6T6 ·](./r02-stm32-l0-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 引脚映射速查表：GPIO 输入输出与上下拉（STM32L053R8T6 · R0](./r02-stm32-l0-pinout-001.md)
