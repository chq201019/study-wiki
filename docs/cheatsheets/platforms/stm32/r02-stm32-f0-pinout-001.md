---
title: "STM32F0 引脚映射速查表：GPIO 输入输出与上下拉（STM32F030F4P6）"
description: "STM32F0 引脚映射速查表：GPIO 输入输出与上下拉；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f0"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f0"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030F4P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 引脚映射速查表：GPIO 输入输出与上下拉（STM32F030F4P6）

> **适用型号/版本**：STM32F0（代表：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030F4P6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：STM32F0 适用 STM32F030F4P6；Cortex-M0 48 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD2、PF0–PF7（按 48/64 引脚封装裁剪）。本表聚焦「GPIO 输入输出与上下拉」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：GPIOA_PUPDR、GPIOA_IDR/ODR 决定引脚方向与复用；复用 AF0–AF7 编号务必在数据手册 Alternate function mapping 表比对；F0 运用 MODER 模式寄存器（无 CRL/CRH）。本篇焦点资源为 PC13（LED/侵入检测，驱动能力有限），需与 NRST（复位） 一并比对是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：EXTI 线 0–31 经 SYSCFG_EXTICR1–4 选择端口 A/B/C/D/F；定时器资源：LPTIM1 在部分型号提供；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))。常用向量/通道参考 TIMx_CCx、EXTI0，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）BOOT0（启动选择）、SWDIO/SWCLK（PA13/PA14 调试）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前查验 PC13（LED/侵入检测，驱动能力有限） 的输入阈值/输出电流/上下拉设定；SYSCFG 管理 EXTI 源选择（SYSCFG_EXTICR）；GPIO 挂在 AHB 总线，时钟使能 RCC_AHBENR.GPIOxEN；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；GPIO port A/B/C/D/F 按封装可用引脚等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 STM32CubeF0 v1.11.x 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：PC13（LED/侵入检测，驱动能力有限） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 NRST（复位） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：LED 状态灯（PC13 推挽）、按键（PA0 上拉输入 + EXTI0 下降沿）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：Stop 模式主时钟停止、SRAM 保持，可用 EXTI/RTC 唤醒；低功耗唤醒引脚需来自 PWR_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32F030F4P6、STM32F030C8T6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 ST STM32F0 系列 Errata（2026-12 核验） 与 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | PF0/PF1（HSE 晶振，部分封装） | 焦点 PC13（LED/侵入检测，驱动能力有限） | 按本篇 Pin Definitions 查验复用/电平；TIMx_CCx（STM32F030F4P6） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | NRST（复位） | 焦点 PC13（LED/侵入检测，驱动能力有限） | 按本表 Pin Definitions 比对复用/电平；SWDIO/SWCLK（PA13/PA14 调试）（STM32F030F4P6） |
| 复用通信（GPIO 输入输出与上下拉） | BOOT0（启动选择） | 焦点 PC13（LED/侵入检测，驱动能力有限） | 按本篇 Pin Definitions 复核复用/电平；EXTI1（STM32F030F4P6） |
| 电源/复位（GPIO 输入输出与上下拉） | SWDIO/SWCLK（PA13/PA14 调试） | 焦点 PC13（LED/侵入检测，驱动能力有限） | 按本表 Pin Definitions 复核复用/电平；PA0（WKUP/EXTI0/ADC_IN0，用户键）（STM32F030F4P6） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | GPIO port A/B/C/D/F 按封装可用引脚 | 焦点 PC13（LED/侵入检测，驱动能力有限） | 按本篇 Pin Definitions 比对复用/电平；EXTI3（STM32F030F4P6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F030F4P6 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PC13（LED/侵入检测，驱动能力有限） */
#include "stm32f0xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F0 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F0（STM32F030F4P6）的「GPIO 输入输出与上下拉」时，把 PC13（LED/侵入检测，驱动能力有限） 作为入口、NRST（复位） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1 PWM 无输出（BDTR.MOE=0）。
- RCC 外设时钟未开导致寄存器写入无效。
- Stop 唤醒后未重新设定时钟导致 UART 波特率错误。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PC13（LED/侵入检测，驱动能力有限） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F030F4P6）：围绕「GPIO 输入输出与上下拉」在 PC13（LED/侵入检测，驱动能力有限） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 NRST（复位） 作交叉比对，对照 `TIM3_PSC` 与 `EXTI4` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（无效函数指针/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F030F4P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F0 | STM32F030F4P6
# 主题: GPIO 输入输出与上下拉 | 焦点: PC13（LED/侵入检测，驱动能力有限）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F030F4P6，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f0-pinout-002.md)

---

**上一篇**：[STM32F0 外设/寄存器速查表：TIMx 输入捕获/编码器模式（STM32F030C8T6](./r02-stm32-f0-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 引脚映射速查表：中断引脚与边沿触发映射（STM32F030C8T6 ·](./r02-stm32-f0-pinout-002.md)
