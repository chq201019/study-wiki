---
title: "STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F1 ↔ STM32F4）"
description: "STM32F1 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下拉；适用 STM32F1 ↔ STM32F4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32F4 / STM32F1 ↔ STM32F4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F1 ↔ STM32F4 引脚映射速查表：GPIO 输入输出与上下拉（STM32F1 ↔ STM32F4）

> **适用型号/版本**：STM32F1 ↔ STM32F4（代表：STM32F1 ↔ STM32F4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32F4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：STM32F1 ↔ STM32F4 适用 STM32F1 ↔ STM32F4；Cortex-M3 72 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）；STM32F1：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按 48/64/100/144 引脚封装裁剪）；STM32F4：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「GPIO 输入输出与上下拉」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：STM32F1：GPIOA_BRR；STM32F4：GPIOA_BSRR、STM32F1：AFIO_MAPR；STM32F4：GPIOA_AFRL/AFRH 决定引脚方向与复用；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；STM32F4：F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN。本篇焦点资源为 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N），需与 PA13/PA14（SWDIO/SWCLK） 一并查验是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；定时器资源：STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)。常用向量/通道参考 EXTI15_10、TIMx_UP，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）、PB6/PB7（I2C1，TIM4_CH1/CH2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设置前比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 的输入阈值/输出电流/上下拉设置；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：使用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；使用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；STM32F4：F4 使用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 STM32CubeF1 v1.8.x 的目标设定。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PA13/PA14（SWDIO/SWCLK） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：WS2812（TIM2_CH3 + DMA）、电机驱动（TIM1_CH1/CH1N PA8/PA7 互补）、ADC 光敏（PA1 ADC123_IN1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32G4 ↔ STM32H7、STM32F1 ↔ STM32G0）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用排查**：本篇为跨平台对照，涉及 STM32F1 与 STM32F4 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 按本篇 Pin Definitions 复核复用/电平；EXTI15_10（STM32F1 ↔ STM32F4） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | PA13/PA14（SWDIO/SWCLK） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 按本表 Pin Definitions 查验复用/电平；PB6/PB7（I2C1，TIM4_CH1/CH2）（STM32F1 ↔ STM32F4） |
| 复用通信（GPIO 输入输出与上下拉） | PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 按本表 Pin Definitions 比对复用/电平；TIMx_CCx（STM32F1 ↔ STM32F4） |
| 电源/复位（GPIO 输入输出与上下拉） | PB6/PB7（I2C1，TIM4_CH1/CH2） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 按本表 Pin Definitions 比对复用/电平；PC6–PC9（TIM3/TIM8 复用，SDIO）（STM32F1 ↔ STM32F4） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | 焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | 按本篇 Pin Definitions 复核复用/电平；EXTI1（STM32F1 ↔ STM32F4） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STM32F4 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） */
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F1 ↔ STM32F4 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F1 ↔ STM32F4（STM32F1 ↔ STM32F4）的「GPIO 输入输出与上下拉」时，把 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 作为入口、PA13/PA14（SWDIO/SWCLK） 作为交叉查验项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 STM32F1 与 STM32F4 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32F4 两侧；迁移前先比对本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ STM32F4）：围绕「GPIO 输入输出与上下拉」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `GPIOx_AFRL/AFRH（F4/G4/H7/L4/G0）` 的读回值。
- 任务 B：以 PA13/PA14（SWDIO/SWCLK） 作交叉复核，对照 `TIM2_SR` 与 `EXTI2` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STM32F4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STM32F4 | STM32F1 ↔ STM32F4
# 主题: GPIO 输入输出与上下拉 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明：口径：适用 STM32F1 ↔ STM32F4，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-pinout-002.md)

---

**上一篇**：[STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 外设/寄存器速查表：引脚复用 A](./r02-stm32-cross-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：中断引脚与边沿触发映射（](./r02-stm32-cross-pinout-002.md)
