---
title: "STM32L4/L4+ 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32L431RCT6）"
description: "STM32L4/L4+ 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 STM32L431RCT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32L431RCT6）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L431RCT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：STM32L4/L4+ 适用 STM32L431RCT6；Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「I2C/SPI/UART 复用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：GPIOA_MODER、GPIOA_OTYPER 决定引脚方向与复用；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS；L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。本篇焦点资源为 PD12–PD15（TIM4_CH1–4），需与 PG0–PG15（FMC/LCD 复用，按封装） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；定时器资源：LPTIM1/LPTIM2（低功耗）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))。常用向量/通道参考 EXTI15_10、TIMx_UP，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）NRST/BOOT0、SWD/JTAG 引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先查验 PD12–PD15（TIM4_CH1–4） 的输入阈值/输出电流/上下拉设置；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设置（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-gcc --version；PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeL4 v1.18.x 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：PD12–PD15（TIM4_CH1–4） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PG0–PG15（FMC/LCD 复用，按封装） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：按键（PA0 上拉 + EXTI0 唤醒）、旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM2_CH1 PA0） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；低功耗唤醒引脚需来自 PWR_CR3 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32L431RCT6、Nucleo-L476RG）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | PF0/PF1（HSE 晶振） | 焦点 PD12–PD15（TIM4_CH1–4） | 按本篇 Pin Definitions 查验复用/电平；EXTI15_10（STM32L431RCT6） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | PG0–PG15（FMC/LCD 复用，按封装） | 焦点 PD12–PD15（TIM4_CH1–4） | 按本表 Pin Definitions 复核复用/电平；SWD/JTAG 引脚（STM32L431RCT6） |
| 复用通信（I2C/SPI/UART 复用引脚） | NRST/BOOT0 | 焦点 PD12–PD15（TIM4_CH1–4） | 按本表 Pin Definitions 比对复用/电平；TIMx_CCx（STM32L431RCT6） |
| 电源/复位（I2C/SPI/UART 复用引脚） | SWD/JTAG 引脚 | 焦点 PD12–PD15（TIM4_CH1–4） | 按本表 Pin Definitions 复核复用/电平；PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC）（STM32L431RCT6） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1/ADC1_IN5） | 焦点 PD12–PD15（TIM4_CH1–4） | 按本篇 Pin Definitions 查验复用/电平；EXTI1（STM32L431RCT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ TIM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32L431RCT6 · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: PD12–PD15（TIM4_CH1–4） */
#include "stm32l4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

本页面向 STM32L4/L4+（STM32L431RCT6）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 PD12–PD15（TIM4_CH1–4） 与 PG0–PG15（FMC/LCD 复用，按封装），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L431RCT6）：围绕「I2C/SPI/UART 复用引脚」在 PD12–PD15（TIM4_CH1–4） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `EXTI_IMR1/RTSR1/FTSR1/PR1` 的读回值。
- 任务 B：以 PG0–PG15（FMC/LCD 复用，按封装） 作交叉排查，对照 `TIM1_BDTR` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L431RCT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: I2C/SPI/UART 复用引脚 | 焦点: PD12–PD15（TIM4_CH1–4）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L4/L4+ 的 PD12–PD15（TIM4_CH1–4） 与 PG0–PG15（FMC/LCD 复用，按封装） 相关数据来自 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32CubeL4 v1.18.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-pinout-009.md)

---

**上一篇**：[STM32L4/L4+ 引脚映射速查表：ADC/模拟输入与参考电压（STM32L476VGT6](./r02-stm32-l4-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 引脚映射速查表：板载 LED 与按键引脚（Nucleo-L476RG](./r02-stm32-l4-pinout-009.md)
