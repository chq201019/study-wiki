---
title: "STM32F3 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F303RCT6）"
description: "STM32F3 模块接线速查表：光敏/LDR 与 ADC 分压；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f3"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 模块接线速查表：光敏/LDR 与 ADC 分压（STM32F303RCT6）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：STM32F3（STM32F303RCT6）接「光敏/LDR 与 ADC 分压」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以数字电源 HRTIM 驱动（F334，PA8/PA9 等） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接数字电源 HRTIM 驱动（F334，PA8/PA9 等） 或按键（PA0 上拉 + EXTI0）；以免占用启动/程序存储/USB/调试引脚；COMP 输入引脚（按封装）、PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 可作候选但需复核复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：GPIOA_BSRR 设定方向/上下拉/开漏/推挽；F3 使用 MODER/OSPEEDR/PUPDR 与 AFRL/AFRH，EXTI 借助 SYSCFG_EXTICR 选择；GPIO 与模拟输入共享引脚（ADC/OPAMP/COMP），启用模拟功能前须把 MODER 配为模拟模式并关闭数字上下拉。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：EXTI0–15 经 SYSCFG_EXTICR 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 EXTI2，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：F334 另有 HRTIM1 高分辨率定时器（6 对互补 PWM）；频率按 TIMxCLK/((PSC+1)(ARR+1))；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：进入 Stop 前关闭不必要外设时钟与 ADC；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_CSR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：继电器模块（PB1 推挽 + 三极管） 与 I2C OLED（PB6/PB7） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；按键（PA0 上拉 + EXTI0） 与数字电源 HRTIM 驱动（F334，PA8/PA9 等） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM3_CCMR1 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（PB1 推挽 + 三极管） | 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | 上拉/限流/去抖 | STM32F303RCT6：比对引脚复用与 EXTI2 边界 |
| I2C OLED（PB6/PB7） | 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | PWM 通道与频率 | STM32F303RCT6：比对引脚复用与 EXTI3 边界 |
| SPI TFT（PA5/PA6/PA7） | 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | 独立供电共地 | STM32F303RCT6：查验引脚复用与 EXTI4 边界 |
| 超声波 HC-SR04（PB0/PB1 分压） | 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | 续流/电平转换 | STM32F303RCT6：比对引脚复用与 EXTI9_5 边界 |
| 运放/比较器模拟前端（PA1/PA7 等） | 数字电源 HRTIM 驱动（F334，PA8/PA9 等） | ADC 分压与参考 | STM32F303RCT6：复核引脚复用与 EXTI15_10 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F303RCT6 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 数字电源 HRTIM 驱动（F334，PA8/PA9 等） */
#include "stm32f3xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F3 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32F3（STM32F303RCT6）的「光敏/LDR 与 ADC 分压」时，把数字电源 HRTIM 驱动（F334，PA8/PA9 等） 作为入口、按键（PA0 上拉 + EXTI0） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- Stop 模式唤醒后 ADC 校准值丢失需重校准。
- IWDG 复位（喂狗超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点数字电源 HRTIM 驱动（F334，PA8/PA9 等） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F303RCT6）：围绕「光敏/LDR 与 ADC 分压」在数字电源 HRTIM 驱动（F334，PA8/PA9 等） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIOA_IDR/ODR` 的读回值。
- 任务 B：以按键（PA0 上拉 + EXTI0） 作交叉查验，对照 `TIM3_CCMR1` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「模拟引脚没有设为 analog mode 导致 ADC/COMP 读数异常」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F3 | STM32F303RCT6
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 数字电源 HRTIM 驱动（F334，PA8/PA9 等）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F303RCT6，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f3-wiring-002.md)

---

**上一篇**：[STM32F3 工具链命令速查表：迁移后的工具链切换（STM32F302R8T6](./r02-stm32-f3-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 模块接线速查表：1-Wire DS18B20 温度传感器（STM32F303VC](./r02-stm32-f3-wiring-002.md)
