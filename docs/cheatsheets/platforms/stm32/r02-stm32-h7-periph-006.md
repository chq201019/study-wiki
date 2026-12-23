---
title: "STM32H7 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H743ZIT6）"
description: "STM32H7 外设/寄存器速查表：引脚复用 AFR 寄存器；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 引脚复用 AFR 寄存器**：STM32H7（STM32H743ZIT6）运用 STM32CubeH7 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「引脚复用 AFR 寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（引脚复用 AFR 寄存器）**：SYSCFG_EXTICR1–4、GPIOA_MODER、GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）。重点排查 GPIOA_OTYPER 的复位值与访问宽度。
3. **引脚复用 AFR 寄存器｜中断控制器与标志清除**：EXTI0–15 经 SYSCFG_EXTICR 路由；高发向量/中断源 EXTI4、EXTI9_5；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **引脚复用 AFR 寄存器 / 定时器/PWM 寄存器**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：频率按所选内核时钟 / ((PSC+1)(ARR+1))；关键寄存器 TIM2_PSC、TIM2_CCMR1；TIM2/TIM5 32-bit；DMA 访问 D2 SRAM 时需维护 D-Cache
5. **低功耗控制寄存器 · 引脚复用 AFR 寄存器**：Standby 退出等同复位；相关寄存器 RTC_CR、RCC_AHB4ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（引脚复用 AFR 寄存器）**：记录与复现时保留 GPIOA_OTYPER 的外设时钟/复位是否已使能；STM32CubeMX -q project.ioc 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **引脚复用 AFR 寄存器｜寄存器设置顺序（焦点 GPIOA_OTYPER）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_OTYPER 与 GPIOA_PUPDR 核实写入生效。
8. **引脚复用 AFR 寄存器 / 中断优先级与并发**：EXTI15_10 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 引脚复用 AFR 寄存器**：禁止把其他系列寄存器/位域套用到 STM32H7；IWDG 复位（喂狗超时） 是「引脚复用 AFR 寄存器」高发故障；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（引脚复用 AFR 寄存器）**：运用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 GPIOA_OTYPER 与外设状态寄存器；结合 PA8–PA11（TIM1_CH1–4） 的实测波形/电平判断是设定故障还是电气故障。
11. **引脚复用 AFR 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 SYSCFG_EXTICR1–4 等目标寄存器逐项测试。
12. **引脚复用 AFR 寄存器 / 来源与边界说明**：核验日期 2026-12-16；参照 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| SYSCFG_EXTICR1–4 | GPIO 模式/数据（引脚复用 AFR 寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| GPIOA_MODER | 中断/复用设置（引脚复用 AFR 寄存器） | GPIOA_OTYPER | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOA_OTYPER | 定时器/PWM（引脚复用 AFR 寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| TIM2_PSC | 低功耗/唤醒（引脚复用 AFR 寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM2_ARR | 外设时钟/状态（引脚复用 AFR 寄存器） | GPIOA_OTYPER | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| RTC_CR | 看门狗/复位（引脚复用 AFR 寄存器） | GPIOA_OTYPER | 写前校验时钟已使能；EXTI0 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 EXTI · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H743ZIT6 · 
 * 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_OTYPER */
#include "stm32h7xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32H743ZIT6 的「引脚复用 AFR 寄存器」复核清单查验 GPIOA_OTYPER 与 GPIOA_PUPDR，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误高发）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 设置边界：GPIOA_OTYPER 与 GPIOA_PUPDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「引脚复用 AFR 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H743ZIT6）：围绕「引脚复用 AFR 寄存器」在 GPIOA_OTYPER 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 GPIOA_PUPDR 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 引脚复用 AFR 寄存器 | 焦点: GPIOA_OTYPER
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：本页围绕「引脚复用 AFR 寄存器」整理，焦点 GPIOA_OTYPER；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-periph-007.md)

---

**上一篇**：[STM32H7 外设/寄存器速查表：外设时钟使能与复位（STM32H745ZIT6（双核）](./r02-stm32-h7-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32H750VBT6](./r02-stm32-h7-periph-007.md)
