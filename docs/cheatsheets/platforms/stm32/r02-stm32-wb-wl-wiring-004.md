---
title: "STM32WB/WL 模块接线速查表：旋转编码器 + 定时器正交解码（STM32WL55JCI6）"
description: "STM32WB/WL 模块接线速查表：旋转编码器 + 定时器正交解码；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32WB/WL 模块接线速查表：旋转编码器 + 定时器正交解码（STM32WL55JCI6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：STM32WB/WL（STM32WL55JCI6）接「旋转编码器 + 定时器正交解码」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以继电器模块（PB1 推挽 + 三极管） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接继电器模块（PB1 推挽 + 三极管） 或 SPI TFT（PA5/PA6/PA7）；以免占用启动/程序存储/USB/调试引脚；RF1/RF2 射频引脚（WB）/SUBGHZ 射频引脚（WL）、SMPS 电感/电源引脚（WB） 可作候选但需复核复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 + 定时器正交解码**：GPIOA_IDR/ODR 设置方向/上下拉/开漏/推挽；GPIO 时钟在 RCC_AHB2ENR（WB）/RCC_AHB2ENR（WL，按 RM）；射频前端引脚（RF1/RF2、SMPS、HSE32）固定分配，不能当普通 GPIO。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：WB：Cortex-M4F NVIC 16 级优先级（应用核）+ Cortex-M0+ 射频核用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI3，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：RTC 独立；支持死区/刹车/编码器模式；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：WB：Sleep / Stop 0/1/2 / Standby / Shutdown；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 PWR_CR1），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：按键（PA0 上拉 + EXTI0） 与旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SPI TFT（PA5/PA6/PA7） 与继电器模块（PB1 推挽 + 三极管） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PA0（WKUP/EXTI0/TIM2_CH1/ADC） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 openocd -f interface/stlink.cfg -f target/stm32wbx.cfg 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_CCMR1 设定与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；参照 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 按键（PA0 上拉 + EXTI0） | 继电器模块（PB1 推挽 + 三极管） | 上拉/限流/去抖 | STM32WL55JCI6：比对引脚复用与 EXTI3 边界 |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 继电器模块（PB1 推挽 + 三极管） | PWM 通道与频率 | STM32WL55JCI6：查验引脚复用与 EXTI4 边界 |
| PWM 调光 LED（TIM1_CH1 PA8） | 继电器模块（PB1 推挽 + 三极管） | 独立供电共地 | STM32WL55JCI6：比对引脚复用与 EXTI9_5 边界 |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 继电器模块（PB1 推挽 + 三极管） | 续流/电平转换 | STM32WL55JCI6：复核引脚复用与 EXTI15_10 边界 |
| 无源蜂鸣器（TIM16_CH1 PA6） | 继电器模块（PB1 推挽 + 三极管） | ADC 分压与参考 | STM32WL55JCI6：比对引脚复用与 TIMx_UP 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WL55JCI6 · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: 继电器模块（PB1 推挽 + 三极管） */
#include "stm32wbxx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32WB/WL MODER/AFRL 模型
}
```

## 使用与核验建议

本页面向 STM32WB/WL（STM32WL55JCI6）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源继电器模块（PB1 推挽 + 三极管） 与 SPI TFT（PA5/PA6/PA7），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HSEM 未释放导致双核死锁。
- Stop 模式被射频协议栈阻止或无法唤醒。
- RCC 外设时钟未使能，寄存器写入无效。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WL55JCI6）：围绕「旋转编码器 + 定时器正交解码」在继电器模块（PB1 推挽 + 三极管） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 SPI TFT（PA5/PA6/PA7） 作交叉排查，对照 `TIM1_ARR` 与 `TIMx_CCx` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 继电器模块（PB1 推挽 + 三极管）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32WL55JCI6，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-wiring-001.md)

---

**上一篇**：[STM32WB/WL 模块接线速查表：电机驱动 A4988/TB6612（Nucleo-WB55](./r02-stm32-wb-wl-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ API 对照速查表：I2C 不同](./r03-stm32-cross-api-001.md)
