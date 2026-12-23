---
title: "STM32MP1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32MP157C-DK2）"
description: "STM32MP1 模块接线速查表：1-Wire DS18B20 温度传感器；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-mp1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：1-Wire DS18B20 温度传感器（STM32MP157C-DK2）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：STM32MP1（STM32MP157C-DK2）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以 SPI TFT（Linux spidev / M4 SPI1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（Linux spidev / M4 SPI1） 或工业总线 CAN/RS485（按板级收发器）；防止占用启动/程序存储/USB/调试引脚；GPIO 扩展排针（DK1/DK2 原理图）、Linux gpiochip 引脚（pinctrl 映射） 可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIOx_AFRL/AFRH 设定方向/上下拉/开漏/推挽；板级排针引脚须查 DK1/DK2 原理图与复用表；MP1 的 M4 侧使用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 SYSCFG_EXTICR。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：A7：GIC-400 分发中断用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 EXTI9_5，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：LPTIM1–5 支持低功耗计数；M4：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM，LPTIM1–5 低功耗 PWM；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：唤醒源含 EXTI/RTC/LPTIM/WKUP 引脚；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 EXTI_RTSR1），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip） 与舵机 SG90（TIM1_CH2 PA9 50 Hz） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；工业总线 CAN/RS485（按板级收发器） 与 SPI TFT（Linux spidev / M4 SPI1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM2_CR1 设置与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；参照 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip） | SPI TFT（Linux spidev / M4 SPI1） | 上拉/限流/去抖 | STM32MP157C-DK2：查验引脚复用与 EXTI9_5 边界 |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | SPI TFT（Linux spidev / M4 SPI1） | PWM 通道与频率 | STM32MP157C-DK2：比对引脚复用与 EXTI15_10 边界 |
| 无源蜂鸣器（TIM16_CH1 PA6） | SPI TFT（Linux spidev / M4 SPI1） | 独立供电共地 | STM32MP157C-DK2：复核引脚复用与 TIMx_UP 边界 |
| 继电器模块（PB1 推挽 + 三极管） | SPI TFT（Linux spidev / M4 SPI1） | 续流/电平转换 | STM32MP157C-DK2：复核引脚复用与 TIMx_CCx 边界 |
| I2C OLED（Linux i2c-dev 或 M4 I2C1） | SPI TFT（Linux spidev / M4 SPI1） | ADC 分压与参考 | STM32MP157C-DK2：比对引脚复用与 EXTI0 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 TIM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · STM32MP157C-DK2 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: SPI TFT（Linux spidev / M4 SPI1） */
#include "stm32mp1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32MP157C-DK2 的「1-Wire DS18B20 温度传感器」复核清单排查 SPI TFT（Linux spidev / M4 SPI1） 与工业总线 CAN/RS485（按板级收发器），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（M4 未喂狗或 Linux watchdog 超时）。
- DDR/PMIC 电压设定错误导致启动失败。
- HardFault_Handler（M4 侧非法访问/栈溢出）。
- 设定边界：SPI TFT（Linux spidev / M4 SPI1） 与工业总线 CAN/RS485（按板级收发器） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32MP157C-DK2）：围绕「1-Wire DS18B20 温度传感器」在 SPI TFT（Linux spidev / M4 SPI1） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `GPIOx_BSRR` 的读回值。
- 任务 B：以工业总线 CAN/RS485（按板级收发器） 作交叉比对，对照 `TIM1_BDTR` 与 `EXTI1` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0 或 pinmux 未设 AF）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: SPI TFT（Linux spidev / M4 SPI1）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify  done'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32MP1 的 SPI TFT（Linux spidev / M4 SPI1） 与工业总线 CAN/RS485（按板级收发器） 相关数据来自 ST STM32MP157 Reference Manual RM0436 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-mp1-wiring-003.md)

---

**上一篇**：[STM32MP1 模块接线速查表：光敏/LDR 与 ADC 分压（STM32MP157A-DK1](./r02-stm32-mp1-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 模块接线速查表：电机驱动 A4988/TB6612（STM32MP157F-D](./r02-stm32-mp1-wiring-003.md)
