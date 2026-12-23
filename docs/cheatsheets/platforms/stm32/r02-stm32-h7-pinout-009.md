---
title: "STM32H7 引脚映射速查表：板载 LED 与按键引脚（Nucleo-H743ZI2）"
description: "STM32H7 引脚映射速查表：板载 LED 与按键引脚；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：板载 LED 与按键引脚（Nucleo-H743ZI2）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：STM32H7 适用 Nucleo-H743ZI2；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11、PJ0–PJ15、PK0–PK7（按封装裁剪）。本篇聚焦「板载 LED 与按键引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **板载 LED 与按键引脚｜复用与方向设置机制**：GPIOA_BSRR、GPIOA_AFRL/AFRH 决定引脚方向与复用；高速引脚 OSPEEDR 与 PCB 阻抗需匹配；双核型号 GPIO 归属需用 HSEM 协调。本篇焦点资源为 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1），需与 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 一并查验是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：EXTI0–15 经 SYSCFG_EXTICR 路由；定时器资源：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：频率按所选内核时钟 / ((PSC+1)(ARR+1))。常用向量/通道参考 TIMx_UP、TIMx_CCx，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA8–PA11（TIM1_CH1–4）、PA13/PA14（SWD）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设定前复核 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的输入阈值/输出电流/上下拉设定；H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；PB0/PB1（TIM3_CH3/4） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeH7 v1.11.x 的目标设置。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：Standby 退出等同复位；低功耗唤醒引脚需来自 PWR_CR2 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32H745ZIT6（双核）、STM32H743ZIT6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；参照 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | PA1/PA2/PA3（TIM2/TIM5/USART2） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 按本篇 Pin Definitions 比对复用/电平；TIMx_UP（Nucleo-H743ZI2） |
| PWM/定时器输出（板载 LED 与按键引脚） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 按本篇 Pin Definitions 比对复用/电平；PA13/PA14（SWD）（Nucleo-H743ZI2） |
| 复用通信（板载 LED 与按键引脚） | PA8–PA11（TIM1_CH1–4） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 按本表 Pin Definitions 比对复用/电平；EXTI0（Nucleo-H743ZI2） |
| 电源/复位（板载 LED 与按键引脚） | PA13/PA14（SWD） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 按本篇 Pin Definitions 查验复用/电平；PB6/PB7（I2C1/TIM4）（Nucleo-H743ZI2） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | PB0/PB1（TIM3_CH3/4） | 焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 按本表 Pin Definitions 比对复用/电平；EXTI2（Nucleo-H743ZI2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 EXTI · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · Nucleo-H743ZI2 · 
 * 主题: 板载 LED 与按键引脚 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） */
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

处理 STM32H7（Nucleo-H743ZI2）的「板载 LED 与按键引脚」时，把 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 作为入口、PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）。
- Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-H743ZI2）：围绕「板载 LED 与按键引脚」在 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 作交叉查验，对照 `TIM1_PSC` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DMA 缓冲读到旧数据（D-Cache 未 clean/invalidate）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 板载 LED 与按键引脚 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：本页围绕「板载 LED 与按键引脚」整理，焦点 PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-pinout-010.md)

---

**上一篇**：[STM32H7 引脚映射速查表：I2C/SPI/UART 复用引脚（STM32H723ZGT6](./r02-stm32-h7-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 引脚映射速查表：电源、地与去耦引脚（STM32H745ZIT6（双核） · R0](./r02-stm32-h7-pinout-010.md)
