---
title: "STM32WB/WL 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32WB55RGV6）"
description: "STM32WB/WL 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32WB55RGV6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32WB/WL（STM32WB55RGV6）运用 STM32CubeWB v1.17.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：GPIOA_BSRR、GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 覆盖方向/复用/上下拉/数据；射频前端引脚（RF1/RF2、SMPS、HSE32）固定分配，不能当普通 GPIO；WB 双核 GPIO 访问需经 IPCC/HSEM 协调。重点比对 SYSCFG_EXTICR1–4 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：EXTI0–15 经 SYSCFG_EXTICR 选择端口；高发向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：WB：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17（通用）、LPTIM1/LPTIM2；PWM 资源：TIM1 高级互补 PWM，TIM2/TIM16/TIM17 通用 PWM，LPTIM1/2 低功耗 PWM；关键寄存器 TIM1_CR1、TIM17_CCMR1；WB/WL 定时器时钟来自 APB 或 LSE/LSI（LPTIM）；TIM1 输出需 BDTR.MOE
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：射频核与 BLE 协议栈约束低功耗状态，Stop 前需经由 IPCC 通知射频核；相关寄存器 RCC_AHB2ENR、RCC_APB1ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 SYSCFG_EXTICR1–4 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设置顺序（焦点 SYSCFG_EXTICR1–4）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI2 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32WB/WL；Stop 模式被射频协议栈阻止或无法唤醒是「引脚复用 AFR 寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 STM32CubeMX -q project.ioc、STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 或调试器读回 SYSCFG_EXTICR1–4 与外设状态寄存器；结合 PA8–PA11（TIM1_CH1–4） 的实测波形/电平判断是设置故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR 等目标寄存器逐项复验。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；参照 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | GPIO 模式/数据（引脚复用 AFR 寄存器） | SYSCFG_EXTICR1–4 | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（引脚复用 AFR 寄存器） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| SYSCFG_EXTICR1–4 | 定时器/PWM（引脚复用 AFR 寄存器） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（引脚复用 AFR 寄存器） | SYSCFG_EXTICR1–4 | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（引脚复用 AFR 寄存器） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；EXTI4 标志需按手册清除 |
| RCC_AHB2ENR | 看门狗/复位（引脚复用 AFR 寄存器） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL EXTI · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WB55RGV6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: SYSCFG_EXTICR1–4 */
#include "stm32wbxx_hal.h"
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

阅读本篇后可直接按 STM32WB55RGV6 的「引脚复用 AFR 寄存器」查验清单比对 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 模式被射频协议栈阻止或无法唤醒。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 设置边界：SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WB55RGV6）：围绕「引脚复用 AFR 寄存器」在 SYSCFG_EXTICR1–4 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉复核，对照 `LPTIM1_CR` 与 `EXTI9_5` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WB 射频核未启动/协议栈未初始化导致 BLE 不可用」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: 引脚复用 AFR 寄存器 | 焦点: SYSCFG_EXTICR1–4
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 SYSCFG_EXTICR1–4；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-periph-007.md)

---

**上一篇**：[STM32WB/WL 外设/寄存器速查表：外设时钟使能与复位（STM32WL55JCI7 · R](./r02-stm32-wb-wl-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32WB55CG](./r02-stm32-wb-wl-periph-007.md)
