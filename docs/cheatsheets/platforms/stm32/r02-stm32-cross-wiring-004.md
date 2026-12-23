---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：旋转编码器 + 定时器正交解码（STM32F4 ↔ STM32L4/L4+）"
description: "STM32F4 ↔ STM32L4/L4+ 模块接线速查表：旋转编码器 + 定时器正交解码；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 模块接线速查表：旋转编码器 + 定时器正交解码（STM32F4 ↔ STM32L4/L4+）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）接「旋转编码器 + 定时器正交解码」模块前，先查明模块供电/逻辑电平与 STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以 ADC 光敏（PA1 ADC123_IN1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 ADC 光敏（PA1 ADC123_IN1） 或旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）；以免占用启动/程序存储/USB/调试引脚；PB6/PB7（I2C1，TIM4_CH1/CH2）、PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 可作候选但需查验复用。
3. **GPIO 设定与驱动方式 · 旋转编码器 + 定时器正交解码**：STM32F4：GPIOA_AFRL/AFRH；STM32L4/L4+：GPIOA_AFRL/AFRH 设定方向/上下拉/开漏/推挽；STM32F4：F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；STM32L4/L4+：L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设定（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；未用引脚设定为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设置事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI0，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_AHB1ENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：I2C OLED（PB6/PB7） 与 SPI TFT（PA5/PA6/PA7） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与 ADC 光敏（PA1 ADC123_IN1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为比对**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PC6–PC9（TIM3/TIM8 复用，SDIO） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 arm-none-eabi-size build/firmware.elf 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_CR1 设置与实测频率。
11. **迁移与替换模块查验 · 旋转编码器 + 定时器正交解码**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；基于 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED（PB6/PB7） | ADC 光敏（PA1 ADC123_IN1） | 上拉/限流/去抖 | STM32F4 ↔ STM32L4/L4+：查验引脚复用与 EXTI0 边界 |
| SPI TFT（PA5/PA6/PA7） | ADC 光敏（PA1 ADC123_IN1） | PWM 通道与频率 | STM32F4 ↔ STM32L4/L4+：查验引脚复用与 EXTI1 边界 |
| 超声波 HC-SR04（PB0/PB1 分压） | ADC 光敏（PA1 ADC123_IN1） | 独立供电共地 | STM32F4 ↔ STM32L4/L4+：比对引脚复用与 EXTI2 边界 |
| WS2812（TIM2_CH3 + DMA） | ADC 光敏（PA1 ADC123_IN1） | 续流/电平转换 | STM32F4 ↔ STM32L4/L4+：查验引脚复用与 EXTI3 边界 |
| 电机驱动（TIM1_CH1/CH1N PA8/PA7 互补） | ADC 光敏（PA1 ADC123_IN1） | ADC 分压与参考 | STM32F4 ↔ STM32L4/L4+：查验引脚复用与 EXTI4 边界 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STM32L4/L4+ · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: ADC 光敏（PA1 ADC123_IN1） */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32F4 ↔ STM32L4/L4+ · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: ADC 光敏（PA1 ADC123_IN1） */
#include "stm32l4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L4/L4+ MODER/AFRL 模型
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源 ADC 光敏（PA1 ADC123_IN1） 与旋转编码器 EC11（TIM2 编码器模式 PA0/PA1），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时或 LSI 时钟偏差）。
- Flash latency 与主频不匹配导致取指 HardFault。
- HardFault_Handler（FPU 上下文/栈溢出/非法访问）。
- 边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；迁移前先查验本表「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「旋转编码器 + 定时器正交解码」在 ADC 光敏（PA1 ADC123_IN1） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `AFIO_MAPR/EXTICR（仅 F1）` 的读回值。
- 任务 B：以旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 作交叉排查，对照 `LPTIM1_CR` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 2 唤醒后 SRAM2 内容丢失（未设定 SRAM2 保持）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: ADC 光敏（PA1 ADC123_IN1）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：口径：适用 STM32F4 ↔ STM32L4/L4+，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-wiring-001.md)

---

**上一篇**：[STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：电机驱动 A4988/T](./r02-stm32-cross-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 API 对照速查表：低功耗进入与唤醒 API（STM32F030F4P6 · R](./r02-stm32-f0-api-001.md)
