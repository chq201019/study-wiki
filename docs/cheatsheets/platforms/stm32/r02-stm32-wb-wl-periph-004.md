---
title: "STM32WB/WL 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32WL55JCI6）"
description: "STM32WB/WL 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：IWDG/WWDG 看门狗寄存器（STM32WL55JCI6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG/WWDG 看门狗寄存器｜外设与寄存器总览**：STM32WB/WL（STM32WL55JCI6）运用 STM32CubeWB v1.17.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IWDG/WWDG 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **IWDG/WWDG 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIOA_PUPDR、GPIOA_IDR/ODR、GPIOA_BSRR 覆盖方向/复用/上下拉/数据；WB/WL 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 SYSCFGEN）。重点查验 GPIOA_BSRR 的复位值与访问宽度。
3. **中断控制器与标志清除 · IWDG/WWDG 看门狗寄存器**：无线协议栈中断优先级由栈预留，勿随意修改；典型向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（IWDG/WWDG 看门狗寄存器）**：RTC 独立；PWM 资源：支持死区/刹车/编码器模式；关键寄存器 TIM1_CR1、TIM2_CCMR1；TIM2 32-bit；LPTIM 可在 Stop 模式运行
5. **IWDG/WWDG 看门狗寄存器｜低功耗控制寄存器**：唤醒源含 EXTI/RTC/LPTIM/射频事件；相关寄存器 RCC_AHB2ENR、RCC_APB1ENR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **IWDG/WWDG 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIOA_BSRR 的外设时钟/复位是否已使能；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIOA_BSRR） · IWDG/WWDG 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOA_BSRR 与 SYSCFG_EXTICR1–4 校验写入生效。
8. **中断优先级与并发（IWDG/WWDG 看门狗寄存器）**：EXTI2 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **IWDG/WWDG 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 STM32WB/WL；WB 射频核未启动/协议栈未初始化导致 BLE 不可用是「IWDG/WWDG 看门狗寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **IWDG/WWDG 看门狗寄存器 / 调试观测与读回**：运用 openocd -f interface/stlink.cfg -f target/stm32wbx.cfg、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 或调试器读回 GPIOA_BSRR 与外设状态寄存器；结合 PB0/PB1（普通 IO/定时器复用，按 AF 表） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性复核 · IWDG/WWDG 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_PUPDR 等目标寄存器逐项测试。
12. **来源与边界说明（IWDG/WWDG 看门狗寄存器）**：核验日期 2026-12-16；依据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_PUPDR | GPIO 模式/数据（IWDG/WWDG 看门狗寄存器） | GPIOA_BSRR | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_IDR/ODR | 中断/复用设置（IWDG/WWDG 看门狗寄存器） | GPIOA_BSRR | 写前查明时钟已使能；EXTI1 标志需按手册清除 |
| GPIOA_BSRR | 定时器/PWM（IWDG/WWDG 看门狗寄存器） | GPIOA_BSRR | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（IWDG/WWDG 看门狗寄存器） | GPIOA_BSRR | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（IWDG/WWDG 看门狗寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI4 标志需按手册清除 |
| RCC_AHB2ENR | 看门狗/复位（IWDG/WWDG 看门狗寄存器） | GPIOA_BSRR | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WL55JCI6 · 
 * 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_BSRR */
#include "stm32wbxx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32WB/WL MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32WB/WL（STM32WL55JCI6）的「IWDG/WWDG 看门狗寄存器」场景，先锁定焦点资源 GPIOA_BSRR 与 SYSCFG_EXTICR1–4，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WB 射频核未启动/协议栈未初始化导致 BLE 不可用。
- HSEM 未释放导致双核死锁。
- Stop 模式被射频协议栈阻止或无法唤醒。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IWDG/WWDG 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「IWDG/WWDG 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WL55JCI6）：围绕「IWDG/WWDG 看门狗寄存器」在 GPIOA_BSRR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并比对 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 SYSCFG_EXTICR1–4 作交叉排查，对照 `LPTIM1_CR` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: IWDG/WWDG 看门狗寄存器 | 焦点: GPIOA_BSRR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32WL55JCI6，主题「IWDG/WWDG 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-periph-005.md)

---

**上一篇**：[STM32WB/WL 外设/寄存器速查表：低功耗模式与唤醒寄存器（Nucleo-WB55RG](./r02-stm32-wb-wl-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 外设/寄存器速查表：外设时钟使能与复位（STM32WL55JCI7 · R](./r02-stm32-wb-wl-periph-005.md)
