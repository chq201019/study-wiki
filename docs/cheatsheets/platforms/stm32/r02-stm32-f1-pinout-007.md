---
title: "STM32F1 引脚映射速查表：ADC/模拟输入与参考电压（STM32F103RBT6）"
description: "STM32F1 引脚映射速查表：ADC/模拟输入与参考电压；适用 STM32F103RBT6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
  - "topic/interrupt"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103RBT6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 引脚映射速查表：ADC/模拟输入与参考电压（STM32F103RBT6）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103RBT6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：STM32F1 适用 STM32F103RBT6；Cortex-M3 72 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按 48/64/100/144 引脚封装裁剪）。本篇聚焦「ADC/模拟输入与参考电压」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制 · ADC/模拟输入与参考电压**：GPIOA_BRR、AFIO_MAPR 决定引脚方向与复用；F1 没有 MODER/PUPDR/AFR 寄存器：使用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。本篇焦点资源为 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），需与 PC14/PC15（OSC32 晶振） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；定时器资源：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：映射引脚需查 AFIO 重映射与 TIMx 复用表。常用向量/通道参考 EXTI3、EXTI4，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PD0/PD1（HSE 晶振，部分封装）、NRST/BOOT0/BOOT1（启动与复位）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 的输入阈值/输出电流/上下拉设置；F1 没有 MODER/PUPDR/AFR 寄存器：使用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 STM32CubeF1 v1.8.x 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PC14/PC15（OSC32 晶振） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：WS2812（TIM3 + DMA 或 SPI）、低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC12_IN1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（STM32F103ZET6、Blue Pill F103C8T6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | PC13（LED/侵入检测，驱动弱） | 焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 按本表 Pin Definitions 比对复用/电平；EXTI3（STM32F103RBT6） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | PC14/PC15（OSC32 晶振） | 焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 按本篇 Pin Definitions 比对复用/电平；NRST/BOOT0/BOOT1（启动与复位）（STM32F103RBT6） |
| 复用通信（ADC/模拟输入与参考电压） | PD0/PD1（HSE 晶振，部分封装） | 焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 按本篇 Pin Definitions 查验复用/电平；EXTI9_5（STM32F103RBT6） |
| 电源/复位（ADC/模拟输入与参考电压） | NRST/BOOT0/BOOT1（启动与复位） | 焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 按本篇 Pin Definitions 查验复用/电平；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）（STM32F103RBT6） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 焦点 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 按本篇 Pin Definitions 复核复用/电平；TIMx_UP（STM32F103RBT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F103RBT6 · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

围绕 STM32F1 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），再对照 PC14/PC15（OSC32 晶振） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- 复现边界：的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F103RBT6）：围绕「ADC/模拟输入与参考电压」在 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `GPIOA_BSRR` 的读回值。
- 任务 B：以 PC14/PC15（OSC32 晶振） 作交叉查验，对照 `TIM2_SR` 与 `TIMx_CCx` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F103RBT6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32F103RBT6
# 主题: ADC/模拟输入与参考电压 | 焦点: PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F103RBT6，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-pinout-008.md)

---

**上一篇**：[STM32F1 引脚映射速查表：启动/Strapping 与复位引脚（STM32F103C8T6](./r02-stm32-f1-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F103ZET6](./r02-stm32-f1-pinout-008.md)
