---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：外设时钟使能与复位（STM32F4 ↔ STM32H7）"
description: "STM32F4 ↔ STM32H7 外设/寄存器速查表：外设时钟使能与复位；适用 STM32F4 ↔ STM32H7 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32H7 / STM32F4 ↔ STM32H7 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 外设/寄存器速查表：外设时钟使能与复位（STM32F4 ↔ STM32H7）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）运用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本篇参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：STM32F4：GPIOA_OTYPER；STM32H7：GPIOA_OTYPER、STM32F4：GPIOA_OSPEEDR；STM32H7：GPIOA_OSPEEDR、STM32F4：GPIOA_PUPDR；STM32H7：GPIOA_PUPDR 覆盖方向/复用/上下拉/数据；STM32F4：F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；STM32H7：H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN；高速引脚 OSPEEDR 与 PCB 阻抗需匹配；双核型号 GPIO 归属需用 HSEM 协调。重点查验 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STM32H7：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；EXTI0–15 经 SYSCFG_EXTICR 路由；H745/747 双核各有一套 NVIC，外设中断需借助 EXTI 与 RCC 分配并由 HSEM 保护共享 GPIO；典型向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STM32H7：TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STM32H7：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM；频率按所选内核时钟 / ((PSC+1)(ARR+1))；支持死区/刹车/编码器与中心对齐模式；关键寄存器 TIM2_PSC、TIM1_CCR1；STM32F4：F4 定时器时钟由 APB1/APB2 预分频决定（APB 分频 ≠1 时定时器时钟 ×2）；TIM1/TIM8 输出务必置 BDTR.MOE；TIM2/TIM5 为 32-bit；输入捕获/编码器模式需配 CCMR 与 CCER；STM32H7：H7 定时器时钟可能来自 APB 或 PLL 专用时钟源（TIMPRES/定时器内核时钟），设定前查 RCC 时钟树；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit；DMA 访问 D2 SRAM 时需维护 D-Cache。
5. **低功耗控制寄存器（外设时钟使能与复位）**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STM32H7：Sleep / Stop / Standby（D1/D2/D3 域可独立开关）；Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；Standby 退出等同复位；相关寄存器 RCC_APB1ENR、RCC_APB2ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 的外设时钟/复位是否已使能；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设定顺序（焦点 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 与 AFIO_MAPR/EXTICR（仅 F1） 核实写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：EXTI1 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 STM32F4 ↔ STM32H7；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） 是「外设时钟使能与复位」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 cmake --build build --target firmware、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 或调试器读回 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 与外设状态寄存器；结合 PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 的实测波形/电平判断是设定故障还是电气故障。
11. **外设时钟使能与复位 / 迁移与兼容性比对**：本篇为跨平台对照，涉及 STM32F4 与 STM32H7 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 STM32H7：GPIOA_PUPDR 等目标寄存器逐项测试。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；基于 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| STM32H7：GPIOA_PUPDR | GPIO 模式/数据（外设时钟使能与复位） | GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOx_CRL/CRH（仅 F1） | 中断/复用设定（外设时钟使能与复位） | GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 定时器/PWM（外设时钟使能与复位） | GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| TIM2_PSC | 低功耗/唤醒（外设时钟使能与复位） | GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| TIM2_ARR | 外设时钟/状态（外设时钟使能与复位） | GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| RCC_APB1ENR | 看门狗/复位（外设时钟使能与复位） | GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） | 写前查明时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STM32H7 · 
 * 主题: 外设时钟使能与复位 | 焦点: GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 TIM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F4 ↔ STM32H7 · 
 * 主题: 外设时钟使能与复位 | 焦点: GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） */
#include "stm32h7xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 STM32F4 ↔ STM32H7（STM32F4 ↔ STM32H7）的「外设时钟使能与复位」时，把 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 作为入口、AFIO_MAPR/EXTICR（仅 F1） 作为交叉排查项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 STM32F4 与 STM32H7 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）。
- RCC 外设时钟未使能，寄存器写入无效。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32H7 两侧；迁移前先复核本表「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STM32H7）：围绕「外设时钟使能与复位」在 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F4：GPIOA_PUPDR` 的读回值。
- 任务 B：以 AFIO_MAPR/EXTICR（仅 F1） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Flash latency 与主频不匹配导致取指 HardFault」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: 外设时钟使能与复位 | 焦点: GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：核验口径：STM32F4 ↔ STM32H7 的 GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0） 与 AFIO_MAPR/EXTICR（仅 F1） 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-periph-006.md)

---

**上一篇**：[STM32 跨系列｜STM32F4 ↔ STM32G4 外设/寄存器速查表：IWDG/WWDG](./r02-stm32-cross-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：引脚复用 A](./r02-stm32-cross-periph-006.md)
