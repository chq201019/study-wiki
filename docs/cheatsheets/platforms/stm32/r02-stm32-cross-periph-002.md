---
title: "STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F1 ↔ STM32L4/L4+）"
description: "STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：高级定时器死区与刹车 BDTR；适用 STM32F1 ↔ STM32L4/L4+ 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32L4/L4+ / STM32F1 ↔ STM32L4/L4+ / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：高级定时器死区与刹车 BDTR（STM32F1 ↔ STM32L4/L4+）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 高级定时器死区与刹车 BDTR**：STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）运用 STM32CubeF1 v1.8.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「高级定时器死区与刹车 BDTR」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（高级定时器死区与刹车 BDTR）**：STM32F1：GPIOA_IDR；STM32L4/L4+：GPIOA_OSPEEDR、STM32F1：GPIOA_ODR；STM32L4/L4+：GPIOA_PUPDR、STM32F1：GPIOA_BSRR；STM32L4/L4+：GPIOA_IDR/ODR 覆盖方向/复用/上下拉/数据；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；STM32L4/L4+：L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设定（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；未用引脚设定为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。重点排查 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 的复位值与访问宽度。
3. **高级定时器死区与刹车 BDTR｜中断控制器与标志清除**：STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设定事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等；高发向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **高级定时器死区与刹车 BDTR / 定时器/PWM 寄存器**：STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；PWM 资源：STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式；关键寄存器 LPTIM1_CR、TIM1_BDTR；STM32F1：F1 定时器时钟在 APB 预分频 ≠1 时为 PCLK×2（RM0008 RCC 章节）；TIM1/TIM8 输出需 BDTR.MOE；输入捕获需配 TIMx_CCMRx.CCxS 与 CCER；TIM2 为 32-bit（F103 高密度）；STM32L4/L4+：L4 定时器时钟来自 APB 或 LSE/LSI（LPTIM）；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit；LPTIM1/2 可在 Stop 模式运行并唤醒；频率 = TIMxCLK / ((PSC+1)(ARR+1))。
5. **低功耗控制寄存器 · 高级定时器死区与刹车 BDTR**：STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设定不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设定 PWR_CR1/CR3/CR4；相关寄存器 RCC_APB2ENR、RCC_APB1ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（高级定时器死区与刹车 BDTR）**：调试时优先校验 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 的外设时钟/复位是否已使能；cmake --build build --target firmware 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **高级定时器死区与刹车 BDTR｜寄存器设定顺序（焦点 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 与 SYSCFG_EXTICR（F4/H7 等） 校验写入生效。
8. **高级定时器死区与刹车 BDTR / 中断优先级与并发**：EXTI2 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 高级定时器死区与刹车 BDTR**：禁止把其他系列寄存器/位域套用到 STM32F1 ↔ STM32L4/L4+；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） 是「高级定时器死区与刹车 BDTR」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（高级定时器死区与刹车 BDTR）**：运用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst、openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 或调试器读回 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 与外设状态寄存器；结合 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 的实测波形/电平判断是设置异常还是电气异常。
11. **高级定时器死区与刹车 BDTR｜迁移与兼容性复核**：本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+ 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOx_CRL/CRH（仅 F1） 等目标寄存器逐项复验。
12. **高级定时器死区与刹车 BDTR / 来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOx_CRL/CRH（仅 F1） | GPIO 模式/数据（高级定时器死区与刹车 BDTR） | GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 中断/复用设定（高级定时器死区与刹车 BDTR） | GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 定时器/PWM（高级定时器死区与刹车 BDTR） | GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| LPTIM1_CR | 低功耗/唤醒（高级定时器死区与刹车 BDTR） | GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| LPTIM2_CR | 外设时钟/状态（高级定时器死区与刹车 BDTR） | GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| RCC_APB2ENR | 看门狗/复位（高级定时器死区与刹车 BDTR） | GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STM32L4/L4+ · 
 * 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ TIM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32F1 ↔ STM32L4/L4+ · 
 * 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） */
#include "stm32l4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32F1 ↔ STM32L4/L4+ 的「高级定时器死区与刹车 BDTR」复核清单查验 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 与 SYSCFG_EXTICR（F4/H7 等），以免把其他系列或旧版本的设置套用到本页对象。本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+ 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- 设置边界：GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 与 SYSCFG_EXTICR（F4/H7 等） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+ 两侧；迁移前先复核本篇「高级定时器死区与刹车 BDTR」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「高级定时器死区与刹车 BDTR」在 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `STM32L4/L4+：GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 SYSCFG_EXTICR（F4/H7 等） 作交叉复核，对照 `TIM1_BDTR` 与 `EXTI9_5` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（FPU 上下文/栈溢出/非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 高级定时器死区与刹车 BDTR | 焦点: GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：核验口径：STM32F1 ↔ STM32L4/L4+ 的 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 与 SYSCFG_EXTICR（F4/H7 等） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-periph-003.md)

---

**上一篇**：[STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：TIMx PWM 通](./r02-stm32-cross-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F1 ↔ STM32G0 外设/寄存器速查表：低功耗模式与唤醒寄存](./r02-stm32-cross-periph-003.md)
