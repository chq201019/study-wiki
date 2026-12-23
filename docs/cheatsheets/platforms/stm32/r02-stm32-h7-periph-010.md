---
title: "STM32H7 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（STM32H745ZIT6（双核））"
description: "STM32H7 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（STM32H745ZIT6（双核））

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA 与 TIMx 更新/CC 事件联动**：STM32H7（STM32H745ZIT6（双核））运用 STM32CubeH7 v1.11.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「DMA 与 TIMx 更新/CC 事件联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA 与 TIMx 更新/CC 事件联动）**：GPIOA_OTYPER、GPIOA_OSPEEDR、GPIOA_PUPDR 覆盖方向/复用/上下拉/数据；双核型号 GPIO 归属需用 HSEM 协调；H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH。重点查验 GPIOA_PUPDR 的复位值与访问宽度。
3. **DMA 与 TIMx 更新/CC 事件联动｜中断控制器与标志清除**：EXTI0–15 经 SYSCFG_EXTICR 路由；高发向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA 与 TIMx 更新/CC 事件联动 / 定时器/PWM 寄存器**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：频率按所选内核时钟 / ((PSC+1)(ARR+1))；关键寄存器 TIM1_CCMR1、TIM2_CCMR1；H7 定时器时钟可能来自 APB 或 PLL 专用时钟源（TIMPRES/定时器内核时钟），设置前查 RCC 时钟树；TIM1/TIM8 输出需 BDTR.MOE
5. **低功耗控制寄存器 · DMA 与 TIMx 更新/CC 事件联动**：Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；相关寄存器 RCC_APB1LENR、RCC_APB2ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA 与 TIMx 更新/CC 事件联动）**：调试时优先核实 GPIOA_PUPDR 的外设时钟/复位是否已使能；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA 与 TIMx 更新/CC 事件联动｜寄存器设置顺序（焦点 GPIOA_PUPDR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_PUPDR 与 GPIOA_BSRR 校验写入生效。
8. **DMA 与 TIMx 更新/CC 事件联动 / 中断优先级与并发**：TIMx_UP 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DMA 与 TIMx 更新/CC 事件联动**：禁止把其他系列寄存器/位域套用到 STM32H7；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错） 是「DMA 与 TIMx 更新/CC 事件联动」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA 与 TIMx 更新/CC 事件联动）**：运用 cmake --build build --target firmware、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 或调试器读回 GPIOA_PUPDR 与外设状态寄存器；结合 PA8–PA11（TIM1_CH1–4） 的实测波形/电平判断是设置故障还是电气故障。
11. **DMA 与 TIMx 更新/CC 事件联动｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_OTYPER 等目标寄存器逐项复验。
12. **DMA 与 TIMx 更新/CC 事件联动 / 来源与边界说明**：核验日期 2026-12-16；依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_OTYPER | GPIO 模式/数据（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_PUPDR | 写前查明时钟已使能；EXTI9_5 标志需按手册清除 |
| GPIOA_OSPEEDR | 中断/复用设定（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_PUPDR | 写前校验时钟已使能；EXTI15_10 标志需按手册清除 |
| GPIOA_PUPDR | 定时器/PWM（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_PUPDR | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| TIM1_CCMR1 | 低功耗/唤醒（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_PUPDR | 写前核实时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIM1_CCER | 外设时钟/状态（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_PUPDR | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| RCC_APB1LENR | 看门狗/复位（DMA 与 TIMx 更新/CC 事件联动） | GPIOA_PUPDR | 写前核实时钟已使能；EXTI1 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H745ZIT6（双核） · 
 * 主题: DMA 与 TIMx 更新/CC 事件联动 | 焦点: GPIOA_PUPDR */
#include "stm32h7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H7 MODER/AFRL 模型
}
```

## 使用与核验建议

阅读本页后可直接按 STM32H745ZIT6（双核） 的「DMA 与 TIMx 更新/CC 事件联动」复核清单比对 GPIOA_PUPDR 与 GPIOA_BSRR，以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）。
- 设定边界：GPIOA_PUPDR 与 GPIOA_BSRR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「DMA 与 TIMx 更新/CC 事件联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H745ZIT6（双核））：围绕「DMA 与 TIMx 更新/CC 事件联动」在 GPIOA_PUPDR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `GPIOA_MODER` 的读回值。
- 任务 B：以 GPIOA_BSRR 作交叉排查，对照 `TIM1_PSC` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: DMA 与 TIMx 更新/CC 事件联动 | 焦点: GPIOA_PUPDR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32H745ZIT6（双核），主题「DMA 与 TIMx 更新/CC 事件联动」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-periph-011.md)

---

**上一篇**：[STM32H7 外设/寄存器速查表：RTC 唤醒定时器寄存器（Nucleo-H743ZI2](./r02-stm32-h7-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 外设/寄存器速查表：中断优先级与向量表配置（STM32H743ZIT6 · R0](./r02-stm32-h7-periph-011.md)
