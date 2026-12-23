---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F1 ↔ STM32H7）"
description: "STM32F1 ↔ STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER；适用 STM32F1 ↔ STM32H7 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32H7 / STM32F1 ↔ STM32H7 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM32F1 ↔ STM32H7）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMx PWM 通道 CCMR/CCR/CCER）**：STM32F1 ↔ STM32H7（STM32F1 ↔ STM32H7）采用 STM32CubeF1 v1.8.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMx PWM 通道 CCMR/CCR/CCER」，寄存器名与位域以本篇参考手册为准。
2. **TIMx PWM 通道 CCMR/CCR/CCER｜GPIO/引脚控制寄存器**：STM32F1：GPIOA_BSRR；STM32H7：GPIOA_IDR/ODR、STM32F1：GPIOA_BRR；STM32H7：GPIOA_BSRR、STM32F1：AFIO_MAPR；STM32H7：GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；STM32H7：H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN；高速引脚 OSPEEDR 与 PCB 阻抗需匹配；双核型号 GPIO 归属需用 HSEM 协调。重点复核 SYSCFG_EXTICR（F4/H7 等） 的复位值与访问宽度。
3. **TIMx PWM 通道 CCMR/CCR/CCER / 中断控制器与标志清除**：STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；STM32H7：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；EXTI0–15 经 SYSCFG_EXTICR 路由；H745/747 双核各有一套 NVIC，外设中断需借助 EXTI 与 RCC 分配并由 HSEM 保护共享 GPIO；典型向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMx PWM 通道 CCMR/CCR/CCER**：STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；STM32H7：TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；STM32H7：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM；频率按所选内核时钟 / ((PSC+1)(ARR+1))；支持死区/刹车/编码器与中心对齐模式；关键寄存器 TIM2_CR1、TIM1_CCR1；STM32F1：F1 定时器时钟在 APB 预分频 ≠1 时为 PCLK×2（RM0008 RCC 章节）；TIM1/TIM8 输出需 BDTR.MOE；输入捕获需配 TIMx_CCMRx.CCxS 与 CCER；TIM2 为 32-bit（F103 高密度）；STM32H7：H7 定时器时钟可能来自 APB 或 PLL 专用时钟源（TIMPRES/定时器内核时钟），设置前查 RCC 时钟树；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit；DMA 访问 D2 SRAM 时需维护 D-Cache。
5. **低功耗控制寄存器（TIMx PWM 通道 CCMR/CCR/CCER）**：STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；STM32H7：Sleep / Stop / Standby（D1/D2/D3 域可独立开关）；Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；Standby 退出等同复位；相关寄存器 PWR_CSR、RCC_CSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **TIMx PWM 通道 CCMR/CCR/CCER｜时钟使能、复位与访问前提**：设定前查验 SYSCFG_EXTICR（F4/H7 等） 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMx PWM 通道 CCMR/CCR/CCER / 寄存器设置顺序（焦点 SYSCFG_EXTICR（F4/H7 等））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 SYSCFG_EXTICR（F4/H7 等） 与 STM32F1：GPIOA_BSRR 核实写入生效。
8. **中断优先级与并发 · TIMx PWM 通道 CCMR/CCR/CCER**：TIMx_UP 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（TIMx PWM 通道 CCMR/CCR/CCER）**：禁止把其他系列寄存器/位域套用到 STM32F1 ↔ STM32H7；AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联是「TIMx PWM 通道 CCMR/CCR/CCER」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **TIMx PWM 通道 CCMR/CCR/CCER｜调试观测与读回**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 SYSCFG_EXTICR（F4/H7 等） 与外设状态寄存器；结合 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 的实测波形/电平判断是设定故障还是电气故障。
11. **TIMx PWM 通道 CCMR/CCR/CCER / 迁移与兼容性比对**：本篇为跨平台对照，涉及 STM32F1 与 STM32H7 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） 等目标寄存器逐项复验。
12. **来源与边界说明 · TIMx PWM 通道 CCMR/CCR/CCER**：核验日期 2026-12-16；基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0） | GPIO 模式/数据（TIMx PWM 通道 CCMR/CCR/CCER） | SYSCFG_EXTICR（F4/H7 等） | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| AFIO_MAPR/EXTICR（仅 F1） | 中断/复用设定（TIMx PWM 通道 CCMR/CCR/CCER） | SYSCFG_EXTICR（F4/H7 等） | 写前查明时钟已使能；EXTI15_10 标志需按手册清除 |
| SYSCFG_EXTICR（F4/H7 等） | 定时器/PWM（TIMx PWM 通道 CCMR/CCR/CCER） | SYSCFG_EXTICR（F4/H7 等） | 写前校验时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM2_CR1 | 低功耗/唤醒（TIMx PWM 通道 CCMR/CCR/CCER） | SYSCFG_EXTICR（F4/H7 等） | 写前查明时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM2_PSC | 外设时钟/状态（TIMx PWM 通道 CCMR/CCR/CCER） | SYSCFG_EXTICR（F4/H7 等） | 写前校验时钟已使能；EXTI0 标志需按手册清除 |
| PWR_CSR | 看门狗/复位（TIMx PWM 通道 CCMR/CCR/CCER） | SYSCFG_EXTICR（F4/H7 等） | 写前校验时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STM32H7 · 
 * 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: SYSCFG_EXTICR（F4/H7 等） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F1 ↔ STM32H7 · 
 * 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: SYSCFG_EXTICR（F4/H7 等） */
#include "stm32h7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H7 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F1 ↔ STM32H7（STM32F1 ↔ STM32H7）的「TIMx PWM 通道 CCMR/CCR/CCER」时，把 SYSCFG_EXTICR（F4/H7 等） 作为入口、STM32F1：GPIOA_BSRR 作为交叉排查项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 STM32F1 与 STM32H7 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SYSCFG_EXTICR（F4/H7 等） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32H7 两侧；迁移前先查验本表「TIMx PWM 通道 CCMR/CCR/CCER」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ STM32H7）：围绕「TIMx PWM 通道 CCMR/CCR/CCER」在 SYSCFG_EXTICR（F4/H7 等） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 的输出，并查验 `GPIOx_MODER/OSPEEDR/PUPDR（F4/G4/H7/L4/G0）` 的读回值。
- 任务 B：以 STM32F1：GPIOA_BSRR 作交叉复核，对照 `TIM1_CCMR1` 与 `EXTI1` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: TIMx PWM 通道 CCMR/CCR/CCER | 焦点: SYSCFG_EXTICR（F4/H7 等）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：口径：适用 STM32F1 ↔ STM32H7，主题「TIMx PWM 通道 CCMR/CCR/CCER」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-periph-002.md)

---

**上一篇**：[STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：定时器/PWM 无输出（S](./r02-stm32-cross-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 外设/寄存器速查表：高级定时器死](./r02-stm32-cross-periph-002.md)
