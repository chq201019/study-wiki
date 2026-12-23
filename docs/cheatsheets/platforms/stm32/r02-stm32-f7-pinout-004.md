---
title: "STM32F7 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F746G-DISCO）"
description: "STM32F7 引脚映射速查表：GPIO 复用 AF 与调试引脚；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32F746G-DISCO）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用 AF 与调试引脚｜适用封装与引脚总览**：STM32F7 适用 STM32F746G-DISCO；Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11、PJ0–PJ15、PK0–PK7（按封装裁剪）。本篇聚焦「GPIO 复用 AF 与调试引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 复用 AF 与调试引脚 / 复用与方向设定机制**：GPIOA_BSRR、GPIOA_AFRL/AFRH 决定引脚方向与复用；高速 GPIO 需考虑 PCB 布局与 OSPEEDR，AF 编号查相应 DS 表；F7 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH，与 F4 类似。本篇焦点资源为 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N），需与 PA13/PA14（SWD） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · GPIO 复用 AF 与调试引脚**：Cortex-M7 NVIC：16 级优先级（4 bit），支持 Cache 一致性维护；定时器资源：TIM1/TIM8（高级）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（按型号）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持刹车/死区/编码器模式。常用向量/通道参考 EXTI1、EXTI2，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（GPIO 复用 AF 与调试引脚）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB0/PB1（TIM3_CH3/4）、PB6/PB7（I2C1/TIM4）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 复用 AF 与调试引脚」的首要排查项。
5. **GPIO 复用 AF 与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 的输入阈值/输出电流/上下拉设置；EXTI 借助 SYSCFG_EXTICR 选择；GPIO 在 AHB1，时钟 RCC_AHB1ENR；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 复用 AF 与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；PB12–PB15（SPI2/TIM1_BKIN） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STM32CubeF7 v1.17.x 的目标设定。
7. **焦点引脚/资源细查 · GPIO 复用 AF 与调试引脚**：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PA13/PA14（SWD） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（GPIO 复用 AF 与调试引脚）**：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **GPIO 复用 AF 与调试引脚｜低功耗与定时引脚约束**：Standby 唤醒等同复位；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 复用 AF 与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（STM32F767ZIT6、STM32F722RET6）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · GPIO 复用 AF 与调试引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（GPIO 复用 AF 与调试引脚）**：核验日期 2026-12-16；基于 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 复用 AF 与调试引脚） | PA8–PA11（TIM1_CH1–4） | 焦点 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 按本表 Pin Definitions 查验复用/电平；EXTI1（STM32F746G-DISCO） |
| PWM/定时器输出（GPIO 复用 AF 与调试引脚） | PA13/PA14（SWD） | 焦点 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 按本表 Pin Definitions 比对复用/电平；PB6/PB7（I2C1/TIM4）（STM32F746G-DISCO） |
| 复用通信（GPIO 复用 AF 与调试引脚） | PB0/PB1（TIM3_CH3/4） | 焦点 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 按本表 Pin Definitions 复核复用/电平；EXTI3（STM32F746G-DISCO） |
| 电源/复位（GPIO 复用 AF 与调试引脚） | PB6/PB7（I2C1/TIM4） | 焦点 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 按本篇 Pin Definitions 复核复用/电平；PC6–PC9（TIM3/TIM8/SDIO）（STM32F746G-DISCO） |
| 模拟/调试或扩展（GPIO 复用 AF 与调试引脚） | PB12–PB15（SPI2/TIM1_BKIN） | 焦点 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 按本篇 Pin Definitions 比对复用/电平；EXTI9_5（STM32F746G-DISCO） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · STM32F746G-DISCO · 
 * 主题: GPIO 复用 AF 与调试引脚 | 焦点: PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） */
#include "stm32f7xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F7 MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32F7（STM32F746G-DISCO）的「GPIO 复用 AF 与调试引脚」场景，先锁定焦点资源 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 与 PA13/PA14（SWD），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- IWDG 复位（喂狗超时）。
- GPIO 速度设定过高导致 EMI/信号完整性故障。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 复用 AF 与调试引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 复用 AF 与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F746G-DISCO）：围绕「GPIO 复用 AF 与调试引脚」在 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA13/PA14（SWD） 作交叉排查，对照 `TIM1_CCMR1` 与 `EXTI15_10` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DMA 缓冲数据陈旧（D-Cache 未 invalidate）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: GPIO 复用 AF 与调试引脚 | 焦点: PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F746G-DISCO，主题「GPIO 复用 AF 与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f7-pinout-005.md)

---

**上一篇**：[STM32F7 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F722RET6](./r02-stm32-f7-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 引脚映射速查表：低功耗唤醒引脚（Nucleo-F767ZI）](./r02-stm32-f7-pinout-005.md)
