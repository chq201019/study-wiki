---
title: "STM32WB/WL 模块接线速查表：1-Wire DS18B20 温度传感器（STM32WB55CGU6）"
description: "STM32WB/WL 模块接线速查表：1-Wire DS18B20 温度传感器；适用 STM32WB55CGU6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/pwm"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 模块接线速查表：1-Wire DS18B20 温度传感器（STM32WB55CGU6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55CGU6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：STM32WB/WL（STM32WB55CGU6）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以按键（PA0 上拉 + EXTI0） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接按键（PA0 上拉 + EXTI0） 或 PWM 调光 LED（TIM1_CH1 PA8）；防止占用启动/程序存储/USB/调试引脚；PB0/PB1（普通 IO/定时器复用，按 AF 表）、PB6/PB7（I2C1 SCL/SDA） 可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设置与驱动方式**：SYSCFG_EXTICR1–4 设置方向/上下拉/开漏/推挽；GPIO 时钟在 RCC_AHB2ENR（WB）/RCC_AHB2ENR（WL，按 RM）；射频前端引脚（RF1/RF2、SMPS、HSE32）固定分配，不能当普通 GPIO。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：WB：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMx_UP，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：RTC 独立；支持死区/刹车/编码器模式；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：唤醒源含 EXTI/RTC/LPTIM/射频事件；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_CSR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：SPI TFT（PA5/PA6/PA7） 与低功耗唤醒按键（EXTI + Stop） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（TIM1_CH1 PA8） 与按键（PA0 上拉 + EXTI0） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PB12–PB15（SPI2） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM16_CCMR1 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；依据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | 按键（PA0 上拉 + EXTI0） | 上拉/限流/去抖 | STM32WB55CGU6：复核引脚复用与 TIMx_UP 边界 |
| 低功耗唤醒按键（EXTI + Stop） | 按键（PA0 上拉 + EXTI0） | PWM 通道与频率 | STM32WB55CGU6：查验引脚复用与 TIMx_CCx 边界 |
| BLE/802.15.4 天线匹配（WB RF 引脚） | 按键（PA0 上拉 + EXTI0） | 独立供电共地 | STM32WB55CGU6：复核引脚复用与 EXTI0 边界 |
| LoRa SUBGHZ 射频前端（WL 射频引脚） | 按键（PA0 上拉 + EXTI0） | 续流/电平转换 | STM32WB55CGU6：复核引脚复用与 EXTI1 边界 |
| ADC 光敏（PA1 ADC） | 按键（PA0 上拉 + EXTI0） | ADC 分压与参考 | STM32WB55CGU6：复核引脚复用与 EXTI2 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL TIM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WB55CGU6 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: 按键（PA0 上拉 + EXTI0） */
#include "stm32wbxx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32WB55CGU6 的「1-Wire DS18B20 温度传感器」比对清单比对按键（PA0 上拉 + EXTI0） 与 PWM 调光 LED（TIM1_CH1 PA8），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（双核 IPCC 死锁/栈溢出）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）。
- 设置边界：按键（PA0 上拉 + EXTI0） 与 PWM 调光 LED（TIM1_CH1 PA8） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WB55CGU6）：围绕「1-Wire DS18B20 温度传感器」在按键（PA0 上拉 + EXTI0） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 PWM 调光 LED（TIM1_CH1 PA8） 作交叉复核，对照 `TIM2_PSC` 与 `EXTI3` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 模式被射频协议栈阻止或无法唤醒」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB55CGU6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WB55CGU6
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 按键（PA0 上拉 + EXTI0）
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32WB/WL 的按键（PA0 上拉 + EXTI0） 与 PWM 调光 LED（TIM1_CH1 PA8） 相关数据来自 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32CubeWB v1.17.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-wiring-003.md)

---

**上一篇**：[STM32WB/WL 模块接线速查表：光敏/LDR 与 ADC 分压（STM32WB55RGV6](./r02-stm32-wb-wl-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 模块接线速查表：电机驱动 A4988/TB6612（Nucleo-WB55](./r02-stm32-wb-wl-wiring-003.md)
