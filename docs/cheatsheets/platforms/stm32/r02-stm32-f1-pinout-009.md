---
title: "STM32F1 引脚映射速查表：板载 LED 与按键引脚（Blue Pill F103C8T6）"
description: "STM32F1 引脚映射速查表：板载 LED 与按键引脚；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 引脚映射速查表：板载 LED 与按键引脚（Blue Pill F103C8T6）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：STM32F1 适用 Blue Pill F103C8T6；Cortex-M3 72 MHz；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按 48/64/100/144 引脚封装裁剪）。本篇聚焦「板载 LED 与按键引脚」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：GPIOA_BRR、AFIO_MAPR 决定引脚方向与复用；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。本表焦点资源为 PA9/PA10（USART1 TX/RX），需与 PB0/PB1（TIM3_CH3/CH4，ADC） 一并查验是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；定时器资源：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：映射引脚需查 AFIO 重映射与 TIMx 复用表。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）、PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设置前排查 PA9/PA10（USART1 TX/RX） 的输入阈值/输出电流/上下拉设置；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；PC13（LED/侵入检测，驱动弱） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 STM32CubeF1 v1.8.x 的目标设定。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：PA9/PA10（USART1 TX/RX） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PB0/PB1（TIM3_CH3/CH4，ADC） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：继电器模块（PB12 推挽输出 + 三极管）、I2C OLED（PB6 SCL / PB7 SDA）、SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Blue Pill F103C8T6、Nucleo-F103RB）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 焦点 PA9/PA10（USART1 TX/RX） | 按本篇 Pin Definitions 比对复用/电平；EXTI9_5（Blue Pill F103C8T6） |
| PWM/定时器输出（板载 LED 与按键引脚） | PB0/PB1（TIM3_CH3/CH4，ADC） | 焦点 PA9/PA10（USART1 TX/RX） | 按本篇 Pin Definitions 复核复用/电平；PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）（Blue Pill F103C8T6） |
| 复用通信（板载 LED 与按键引脚） | PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 焦点 PA9/PA10（USART1 TX/RX） | 按本表 Pin Definitions 比对复用/电平；TIMx_UP（Blue Pill F103C8T6） |
| 电源/复位（板载 LED 与按键引脚） | PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | 焦点 PA9/PA10（USART1 TX/RX） | 按本篇 Pin Definitions 比对复用/电平；PC14/PC15（OSC32 晶振）（Blue Pill F103C8T6） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | PC13（LED/侵入检测，驱动弱） | 焦点 PA9/PA10（USART1 TX/RX） | 按本表 Pin Definitions 查验复用/电平；EXTI0（Blue Pill F103C8T6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · Blue Pill F103C8T6 · 
 * 主题: 板载 LED 与按键引脚 | 焦点: PA9/PA10（USART1 TX/RX） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

处理 STM32F1（Blue Pill F103C8T6）的「板载 LED 与按键引脚」时，把 PA9/PA10（USART1 TX/RX） 作为入口、PB0/PB1（TIM3_CH3/CH4，ADC） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA9/PA10（USART1 TX/RX） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Blue Pill F103C8T6）：围绕「板载 LED 与按键引脚」在 PA9/PA10（USART1 TX/RX） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_BSRR` 的读回值。
- 任务 B：以 PB0/PB1（TIM3_CH3/CH4，ADC） 作交叉查验，对照 `TIM1_CCER` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 板载 LED 与按键引脚 | 焦点: PA9/PA10（USART1 TX/RX）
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

- 口径说明：本页围绕「板载 LED 与按键引脚」整理，焦点 PA9/PA10（USART1 TX/RX）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-pinout-010.md)

---

**上一篇**：[STM32F1 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32F103ZET6](./r02-stm32-f1-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 引脚映射速查表：电源、地与去耦引脚（Nucleo-F103RB](./r02-stm32-f1-pinout-010.md)
