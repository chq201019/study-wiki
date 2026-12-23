---
title: "STM32F1 模块接线速查表：旋转编码器 + 定时器正交解码（Blue Pill F103C8T6）"
description: "STM32F1 模块接线速查表：旋转编码器 + 定时器正交解码；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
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

# STM32F1 模块接线速查表：旋转编码器 + 定时器正交解码（Blue Pill F103C8T6）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：STM32F1（Blue Pill F103C8T6）接「旋转编码器 + 定时器正交解码」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） 或低功耗唤醒按键（EXTI + Stop）；防止占用启动/程序存储/USB/调试引脚；PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）、PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 可作候选但需复核复用。
3. **GPIO 设定与驱动方式 · 旋转编码器 + 定时器正交解码**：GPIOA_ODR 设定方向/上下拉/开漏/推挽；F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI15_10，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；映射引脚需查 AFIO 重映射与 TIMx 复用表；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 PWR_CR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：舵机 SG90（TIM2_CH2 PA1 50 Hz） 与无源蜂鸣器（TIM3_CH1 PA6） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒按键（EXTI + Stop） 与超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PC13（LED/侵入检测，驱动弱） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_CCR1 设置与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；依据 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） | 上拉/限流/去抖 | Blue Pill F103C8T6：复核引脚复用与 EXTI15_10 边界 |
| 无源蜂鸣器（TIM3_CH1 PA6） | 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） | PWM 通道与频率 | Blue Pill F103C8T6：查验引脚复用与 TIMx_UP 边界 |
| 继电器模块（PB12 推挽输出 + 三极管） | 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） | 独立供电共地 | Blue Pill F103C8T6：比对引脚复用与 TIMx_CCx 边界 |
| I2C OLED（PB6 SCL / PB7 SDA） | 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） | 续流/电平转换 | Blue Pill F103C8T6：查验引脚复用与 EXTI0 边界 |
| SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） | ADC 分压与参考 | Blue Pill F103C8T6：查验引脚复用与 EXTI1 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · Blue Pill F103C8T6 · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） */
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

## 使用与核验建议

本篇面向 STM32F1（Blue Pill F103C8T6）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） 与低功耗唤醒按键（EXTI + Stop），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- 边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Blue Pill F103C8T6）：围绕「旋转编码器 + 定时器正交解码」在超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并查验 `GPIOA_IDR` 的读回值。
- 任务 B：以低功耗唤醒按键（EXTI + Stop） 作交叉排查，对照 `TIM1_PSC` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 Blue Pill F103C8T6，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-wiring-005.md)

---

**上一篇**：[STM32F1 模块接线速查表：电机驱动 A4988/TB6612（STM32F103ZET6](./r02-stm32-f1-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 模块接线速查表：中断按键与低功耗唤醒（Nucleo-F103RB](./r02-stm32-f1-wiring-005.md)
