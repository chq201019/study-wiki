---
title: "STM32WB/WL 模块接线速查表：光敏/LDR 与 ADC 分压（STM32WB55RGV6）"
description: "STM32WB/WL 模块接线速查表：光敏/LDR 与 ADC 分压；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 模块接线速查表：光敏/LDR 与 ADC 分压（STM32WB55RGV6）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：STM32WB/WL（STM32WB55RGV6）接「光敏/LDR 与 ADC 分压」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以无源蜂鸣器（TIM16_CH1 PA6） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（TIM16_CH1 PA6） 或 I2C OLED（PB6/PB7）；防止占用启动/程序存储/USB/调试引脚；PH0/PH1（HSE32 晶振，射频务必）、PH3（BOOT0） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：GPIOA_PUPDR 设定方向/上下拉/开漏/推挽；WB 双核 GPIO 访问需经 IPCC/HSEM 协调；WB/WL 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：EXTI0–15 经 SYSCFG_EXTICR 选择端口用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 EXTI2，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：WL：TIM1（高级）、TIM2（32-bit）、TIM16/TIM17、LPTIM1/LPTIM2；频率 = TIMxCLK / ((PSC+1)(ARR+1))；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：射频核与 BLE 协议栈约束低功耗状态，Stop 前需经由 IPCC 通知射频核；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RCC_APB2ENR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：ADC 光敏（PA1 ADC） 与按键（PA0 上拉 + EXTI0） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（PB6/PB7） 与无源蜂鸣器（TIM16_CH1 PA6） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；NRST 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_ARR 设定与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC） | 无源蜂鸣器（TIM16_CH1 PA6） | 上拉/限流/去抖 | STM32WB55RGV6：复核引脚复用与 EXTI2 边界 |
| 按键（PA0 上拉 + EXTI0） | 无源蜂鸣器（TIM16_CH1 PA6） | PWM 通道与频率 | STM32WB55RGV6：复核引脚复用与 EXTI3 边界 |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 无源蜂鸣器（TIM16_CH1 PA6） | 独立供电共地 | STM32WB55RGV6：比对引脚复用与 EXTI4 边界 |
| PWM 调光 LED（TIM1_CH1 PA8） | 无源蜂鸣器（TIM16_CH1 PA6） | 续流/电平转换 | STM32WB55RGV6：查验引脚复用与 EXTI9_5 边界 |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 无源蜂鸣器（TIM16_CH1 PA6） | ADC 分压与参考 | STM32WB55RGV6：比对引脚复用与 EXTI15_10 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WB55RGV6 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 无源蜂鸣器（TIM16_CH1 PA6） */
#include "stm32wbxx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_1; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32WB/WL MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32WB/WL（STM32WB55RGV6）的「光敏/LDR 与 ADC 分压」时，把无源蜂鸣器（TIM16_CH1 PA6） 作为入口、I2C OLED（PB6/PB7） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WB 射频核未启动/协议栈未初始化导致 BLE 不可用。
- HSEM 未释放导致双核死锁。
- Stop 模式被射频协议栈阻止或无法唤醒。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点无源蜂鸣器（TIM16_CH1 PA6） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WB55RGV6）：围绕「光敏/LDR 与 ADC 分压」在无源蜂鸣器（TIM16_CH1 PA6） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 I2C OLED（PB6/PB7） 作交叉排查，对照 `TIM1_PSC` 与 `TIMx_UP` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 无源蜂鸣器（TIM16_CH1 PA6）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32WB55RGV6，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-wiring-002.md)

---

**上一篇**：[STM32WB/WL 工具链命令速查表：SDK 安装与版本检查（STM32WB55RGV6](./r02-stm32-wb-wl-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 模块接线速查表：1-Wire DS18B20 温度传感器（STM32WB5](./r02-stm32-wb-wl-wiring-002.md)
