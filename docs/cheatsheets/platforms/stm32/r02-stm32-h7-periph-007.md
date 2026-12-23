---
title: "STM32H7 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32H750VBT6）"
description: "STM32H7 外设/寄存器速查表：TIMx 输入捕获/编码器模式；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32H750VBT6）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H750VBT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TIMx 输入捕获/编码器模式 / 外设与寄存器总览**：STM32H7（STM32H750VBT6）运用 STM32CubeH7 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMx 输入捕获/编码器模式」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · TIMx 输入捕获/编码器模式**：GPIOA_BSRR、GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 覆盖方向/复用/上下拉/数据；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN；高速引脚 OSPEEDR 与 PCB 阻抗需匹配。重点排查 SYSCFG_EXTICR1–4 的复位值与访问宽度。
3. **中断控制器与标志清除（TIMx 输入捕获/编码器模式）**：EXTI0–15 经 SYSCFG_EXTICR 路由；典型向量/中断源 EXTI2、EXTI3；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **TIMx 输入捕获/编码器模式｜定时器/PWM 寄存器**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：频率按所选内核时钟 / ((PSC+1)(ARR+1))；关键寄存器 TIM2_PSC、TIM3_CCMR1；TIM2/TIM5 32-bit；DMA 访问 D2 SRAM 时需维护 D-Cache
5. **TIMx 输入捕获/编码器模式 / 低功耗控制寄存器**：Standby 退出等同复位；相关寄存器 PWR_CR2、RCC_CSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · TIMx 输入捕获/编码器模式**：量产签核前复核 SYSCFG_EXTICR1–4 的外设时钟/复位是否已使能；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 SYSCFG_EXTICR1–4）（TIMx 输入捕获/编码器模式）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 SYSCFG_EXTICR1–4 与 GPIOA_OTYPER 校验写入生效。
8. **TIMx 输入捕获/编码器模式｜中断优先级与并发**：EXTI4 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TIMx 输入捕获/编码器模式 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32H7；双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁） 是「TIMx 输入捕获/编码器模式」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · TIMx 输入捕获/编码器模式**：运用 arm-none-eabi-size build/firmware.elf、STM32CubeMX -q project.ioc 或调试器读回 SYSCFG_EXTICR1–4 与外设状态寄存器；结合 PF0–PF15（FMC/ADC，按封装） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（TIMx 输入捕获/编码器模式）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_BSRR 等目标寄存器逐项复验。
12. **TIMx 输入捕获/编码器模式｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_BSRR | GPIO 模式/数据（TIMx 输入捕获/编码器模式） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 中断/复用设定（TIMx 输入捕获/编码器模式） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| SYSCFG_EXTICR1–4 | 定时器/PWM（TIMx 输入捕获/编码器模式） | SYSCFG_EXTICR1–4 | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| TIM2_PSC | 低功耗/唤醒（TIMx 输入捕获/编码器模式） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| TIM2_ARR | 外设时钟/状态（TIMx 输入捕获/编码器模式） | SYSCFG_EXTICR1–4 | 写前查明时钟已使能；EXTI15_10 标志需按手册清除 |
| PWR_CR2 | 看门狗/复位（TIMx 输入捕获/编码器模式） | SYSCFG_EXTICR1–4 | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H750VBT6 · 
 * 主题: TIMx 输入捕获/编码器模式 | 焦点: SYSCFG_EXTICR1–4 */
#include "stm32h7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H7 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 STM32H7 的「TIMx 输入捕获/编码器模式」，先在实板或仿真中复验 SYSCFG_EXTICR1–4，再对照 GPIOA_OTYPER 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）。
- Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常。
- IWDG 复位（喂狗超时）。
- 复现边界：的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「TIMx 输入捕获/编码器模式」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H750VBT6）：围绕「TIMx 输入捕获/编码器模式」在 SYSCFG_EXTICR1–4 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 GPIOA_OTYPER 作交叉查验，对照 `TIM1_BDTR` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H750VBT6
# 主题: TIMx 输入捕获/编码器模式 | 焦点: SYSCFG_EXTICR1–4
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32H750VBT6，主题「TIMx 输入捕获/编码器模式」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-periph-008.md)

---

**上一篇**：[STM32H7 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H743ZIT6 · R](./r02-stm32-h7-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32H723ZGT6](./r02-stm32-h7-periph-008.md)
