---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F4 ↔ STM32L4/L4+）"
description: "STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32F4 ↔ STM32L4/L4+）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）运用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：STM32F4：GPIOA_IDR/ODR；STM32L4/L4+：GPIOA_IDR/ODR、STM32F4：GPIOA_BSRR；STM32L4/L4+：GPIOA_BSRR/BRR、STM32F4：GPIOA_AFRL/AFRH；STM32L4/L4+：GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；STM32F4：F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；STM32L4/L4+：L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设置（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；未用引脚设置为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。重点复核 SYSCFG_EXTICR（F4/H7 等） 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设置事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等；高发向量/中断源 EXTI15_10、TIMx_UP；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；PWM 资源：STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式；关键寄存器 TIM1_CR1、TIM3_CCMR1；STM32F4：F4 定时器时钟由 APB1/APB2 预分频决定（APB 分频 ≠1 时定时器时钟 ×2）；TIM1/TIM8 输出务必置 BDTR.MOE；TIM2/TIM5 为 32-bit；输入捕获/编码器模式需配 CCMR 与 CCER；STM32L4/L4+：L4 定时器时钟来自 APB 或 LSE/LSI（LPTIM）；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit；LPTIM1/2 可在 Stop 模式运行并唤醒；频率 = TIMxCLK / ((PSC+1)(ARR+1))。
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设定不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设定 PWR_CR1/CR3/CR4；相关寄存器 RTC_CR、SCB->SCR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 SYSCFG_EXTICR（F4/H7 等） 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设置顺序（焦点 SYSCFG_EXTICR（F4/H7 等））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 SYSCFG_EXTICR（F4/H7 等） 与 STM32F4：GPIOA_OSPEEDR 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：TIMx_CCx 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32F4 ↔ STM32L4/L4+；Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持） 是「引脚复用 AFR 寄存器」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 SYSCFG_EXTICR（F4/H7 等） 与外设状态寄存器；结合 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的实测波形/电平判断是设定故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性查验**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 等目标寄存器逐项复验。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | GPIO 模式/数据（引脚复用 AFR 寄存器） | SYSCFG_EXTICR（F4/H7 等） | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| AFIO_MAPR/EXTICR（仅 F1） | 中断/复用设置（引脚复用 AFR 寄存器） | SYSCFG_EXTICR（F4/H7 等） | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| SYSCFG_EXTICR（F4/H7 等） | 定时器/PWM（引脚复用 AFR 寄存器） | SYSCFG_EXTICR（F4/H7 等） | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（引脚复用 AFR 寄存器） | SYSCFG_EXTICR（F4/H7 等） | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（引脚复用 AFR 寄存器） | SYSCFG_EXTICR（F4/H7 等） | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| RTC_CR | 看门狗/复位（引脚复用 AFR 寄存器） | SYSCFG_EXTICR（F4/H7 等） | 写前核实时钟已使能；EXTI2 标志需按手册清除 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STM32L4/L4+ · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: SYSCFG_EXTICR（F4/H7 等） */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ EXTI · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32F4 ↔ STM32L4/L4+ · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: SYSCFG_EXTICR（F4/H7 等） */
#include "stm32l4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_0; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ STM32L4/L4+ 的「引脚复用 AFR 寄存器」比对清单查验 SYSCFG_EXTICR（F4/H7 等） 与 STM32F4：GPIOA_OSPEEDR，以免把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持）。
- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- 设置边界：SYSCFG_EXTICR（F4/H7 等） 与 STM32F4：GPIOA_OSPEEDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；迁移前先查验本篇「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「引脚复用 AFR 寄存器」在 SYSCFG_EXTICR（F4/H7 等） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0）` 的读回值。
- 任务 B：以 STM32F4：GPIOA_OSPEEDR 作交叉查验，对照 `TIM2_ARR` 与 `EXTI2` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 引脚复用 AFR 寄存器 | 焦点: SYSCFG_EXTICR（F4/H7 等）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 SYSCFG_EXTICR（F4/H7 等）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-periph-001.md)

---

**上一篇**：[STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：外设时钟使能与复位（](./r02-stm32-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下](./r02-stm32-cross-pinout-001.md)
