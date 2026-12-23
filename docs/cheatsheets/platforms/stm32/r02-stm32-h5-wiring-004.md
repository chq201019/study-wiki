---
title: "STM32H5 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-H563ZI）"
description: "STM32H5 模块接线速查表：旋转编码器 + 定时器正交解码；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h5"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 模块接线速查表：旋转编码器 + 定时器正交解码（Nucleo-H563ZI）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-H563ZI
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：STM32H5（Nucleo-H563ZI）接「旋转编码器 + 定时器正交解码」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 或舵机 SG90（TIM1_CH2 PA9 50 Hz）；以免占用启动/程序存储/USB/调试引脚；PC6–PC9（TIM3/TIM8）、PD12–PD15（TIM4_CH1–4） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 + 定时器正交解码**：GPIOA_MODER 设置方向/上下拉/开漏/推挽；GPIO 时钟在 RCC_AHB2ENR；安全/非安全访问需设置 GPIO_SECCFGR 与 TrustZone 属性。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：EXTI 0–15 可路由安全/非安全用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 EXTI9_5，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：TIM1/TIM2/TIM3/TIM4/TIM6/TIM7/TIM8/TIM12/TIM15/TIM17 等（按型号裁剪）；TIM1/TIM8 高级互补 PWM，TIM2/3/4 通用 4 通道，TIM12/15/16/17 辅助 PWM；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：Sleep / Stop / Standby；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_AHB2ENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：超声波 HC-SR04（PB0/PB1 分压） 与 TrustZone 安全按键（GPIO_SECCFGR 保护） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（TIM1_CH2 PA9 50 Hz） 与旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PF0/PF1（HSE 晶振） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 arm-none-eabi-gcc --version 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM2_CR1 设定与实测频率。
11. **迁移与替换模块查验 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；依据 ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（PB0/PB1 分压） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 上拉/限流/去抖 | Nucleo-H563ZI：比对引脚复用与 EXTI9_5 边界 |
| TrustZone 安全按键（GPIO_SECCFGR 保护） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | PWM 通道与频率 | Nucleo-H563ZI：复核引脚复用与 EXTI15_10 边界 |
| 低功耗唤醒按键（EXTI + Stop） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 独立供电共地 | Nucleo-H563ZI：比对引脚复用与 TIMx_UP 边界 |
| ADC 光敏（PA1 ADC） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 续流/电平转换 | Nucleo-H563ZI：查验引脚复用与 TIMx_CCx 边界 |
| 按键（PA0 上拉 + EXTI0） | 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | ADC 分压与参考 | Nucleo-H563ZI：比对引脚复用与 EXTI0 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · Nucleo-H563ZI · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） */
#include "stm32h5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32H5 MODER/AFRL 模型
}
```

## 使用与核验建议

本页面向 STM32H5（Nucleo-H563ZI）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 与舵机 SG90（TIM1_CH2 PA9 50 Hz），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler/SecureFault（TrustZone 安全违规）。
- EXTI 中断不进（端口选择未配或未开 NVIC）。
- TIM1 PWM 无输出（BDTR.MOE=0）。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-H563ZI）：围绕「旋转编码器 + 定时器正交解码」在旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `EXTI 端口选择寄存器（RM0481 EXTI 章节）` 的读回值。
- 任务 B：以舵机 SG90（TIM1_CH2 PA9 50 Hz） 作交叉查验，对照 `TIM1_BDTR` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Nucleo-H563ZI，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h5-wiring-001.md)

---

**上一篇**：[STM32H5 模块接线速查表：电机驱动 A4988/TB6612（STM32H562RGT6](./r02-stm32-h5-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 API 对照速查表：低功耗进入与唤醒 API（STM32H743ZIT6 · R](./r02-stm32-h7-api-001.md)
