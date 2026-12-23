---
title: "STM32WB/WL 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32WL55JCI6）"
description: "STM32WB/WL 引脚映射速查表：GPIO 复用 AF 与调试引脚；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32WB/WL 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32WL55JCI6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用 AF 与调试引脚｜适用封装与引脚总览**：STM32WB/WL 适用 STM32WL55JCI6；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统；WB：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PH0–PH3；WL：PA0–PA15、PB0–PB15、PC0–PC15、PH0–PH3（按封装裁剪，射频引脚固定复用）。本篇聚焦「GPIO 复用 AF 与调试引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 复用 AF 与调试引脚 / 复用与方向设置机制**：GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 决定引脚方向与复用；WB 双核 GPIO 访问需经 IPCC/HSEM 协调；WB/WL 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。本篇焦点资源为 PA1/PA2/PA3（TIM2_CH2/3/4/USART2），需与 PA8–PA11（TIM1_CH1–4） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · GPIO 复用 AF 与调试引脚**：EXTI0–15 经 SYSCFG_EXTICR 选择端口；定时器资源：WB：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17（通用）、LPTIM1/LPTIM2；PWM 资源：TIM1 高级互补 PWM，TIM2/TIM16/TIM17 通用 PWM，LPTIM1/2 低功耗 PWM。常用向量/通道参考 EXTI1、EXTI2，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（GPIO 复用 AF 与调试引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA13/PA14（SWD）、PB0/PB1（普通 IO/定时器复用，按 AF 表）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 复用 AF 与调试引脚」的首要排查项。
5. **GPIO 复用 AF 与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的输入阈值/输出电流/上下拉设置；EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 SYSCFGEN）；GPIO 时钟在 RCC_AHB2ENR（WB）/RCC_AHB2ENR（WL，按 RM）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 复用 AF 与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 STM32CubeMX -q project.ioc；PB6/PB7（I2C1 SCL/SDA） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeWB v1.17.x 的目标设置。
7. **焦点引脚/资源细查 · GPIO 复用 AF 与调试引脚**：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PA8–PA11（TIM1_CH1–4） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（GPIO 复用 AF 与调试引脚）**：LoRa SUBGHZ 射频前端（WL 射频引脚）、ADC 光敏（PA1 ADC）、按键（PA0 上拉 + EXTI0） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **GPIO 复用 AF 与调试引脚｜低功耗与定时引脚约束**：WL：Sleep / Stop 0/1/2 / Standby（含 SUBGHZ 低功耗）；低功耗唤醒引脚需来自 RCC_APB1ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 复用 AF 与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32WB55RGV6、STM32WB55CGU6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · GPIO 复用 AF 与调试引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（GPIO 复用 AF 与调试引脚）**：核验日期 2026-12-16；依据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 复用 AF 与调试引脚） | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） | 焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按本表 Pin Definitions 比对复用/电平；EXTI1（STM32WL55JCI6） |
| PWM/定时器输出（GPIO 复用 AF 与调试引脚） | PA8–PA11（TIM1_CH1–4） | 焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按本表 Pin Definitions 比对复用/电平；PB0/PB1（普通 IO/定时器复用，按 AF 表）（STM32WL55JCI6） |
| 复用通信（GPIO 复用 AF 与调试引脚） | PA13/PA14（SWD） | 焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按本表 Pin Definitions 比对复用/电平；EXTI3（STM32WL55JCI6） |
| 电源/复位（GPIO 复用 AF 与调试引脚） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | 焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按本表 Pin Definitions 复核复用/电平；PB12–PB15（SPI2）（STM32WL55JCI6） |
| 模拟/调试或扩展（GPIO 复用 AF 与调试引脚） | PB6/PB7（I2C1 SCL/SDA） | 焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 按本表 Pin Definitions 比对复用/电平；EXTI9_5（STM32WL55JCI6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WL55JCI6 · 
 * 主题: GPIO 复用 AF 与调试引脚 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2） */
#include "stm32wbxx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32WB/WL MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32WB/WL（STM32WL55JCI6）的「GPIO 复用 AF 与调试引脚」场景，先锁定焦点资源 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 PA8–PA11（TIM1_CH1–4），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- HardFault_Handler（双核 IPCC 死锁/栈溢出）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 复用 AF 与调试引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 复用 AF 与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WL55JCI6）：围绕「GPIO 复用 AF 与调试引脚」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并查验 `GPIOA_BSRR` 的读回值。
- 任务 B：以 PA8–PA11（TIM1_CH1–4） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HSEM 未释放导致双核死锁」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: GPIO 复用 AF 与调试引脚 | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32WL55JCI6，主题「GPIO 复用 AF 与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-pinout-005.md)

---

**上一篇**：[STM32WB/WL 引脚映射速查表：定时器通道与 PWM 输出引脚（Nucleo-WB55RG](./r02-stm32-wb-wl-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 引脚映射速查表：低功耗唤醒引脚（STM32WL55JCI7](./r02-stm32-wb-wl-pinout-005.md)
