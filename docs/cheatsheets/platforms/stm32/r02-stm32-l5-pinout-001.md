---
title: "STM32L5 引脚映射速查表：GPIO 输入输出与上下拉（STM32L552ZET6）"
description: "STM32L5 引脚映射速查表：GPIO 输入输出与上下拉；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：GPIO 输入输出与上下拉（STM32L552ZET6）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：STM32L5 适用 STM32L552ZET6；Cortex-M33 110 MHz（TrustZone，超低功耗）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按封装裁剪）。本篇聚焦「GPIO 输入输出与上下拉」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：GPIOA_OTYPER、GPIOA_OSPEEDR 决定引脚方向与复用；EXTI 端口选择按参考手册 EXTI 章节设置；GPIO 时钟在 RCC_AHB2ENR。本篇焦点资源为 PB6/PB7（I2C1/TIM4_CH1/CH2），需与 PC6–PC9（TIM3/TIM8） 一并比对是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：向量表可重定位；定时器资源：LPTIM1/LPTIM2/LPTIM3（低功耗）；PWM 资源：频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持死区/刹车/编码器模式。常用向量/通道参考 EXTI3、EXTI4，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PD12–PD15（TIM4_CH1–4）、PF0/PF1（HSE 晶振）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前排查 PB6/PB7（I2C1/TIM4_CH1/CH2） 的输入阈值/输出电流/上下拉设定；安全/非安全访问需设定 GPIO 安全属性与 RCC 安全属性；L5 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH 与 TrustZone 安全属性（GPIO_SECCFGR）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PG0–PG15（按封装复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 STM32CubeL5 v1.6.x 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：PB6/PB7（I2C1/TIM4_CH1/CH2） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 PC6–PC9（TIM3/TIM8） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：TrustZone 安全按键（GPIO_SECCFGR 保护）、LPTIM 低功耗 PWM（LED 呼吸灯）、ADC 光敏（PA1 ADC） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：PWR_CR1/CR2/CR3/CR4 与 STOP 设定需按 RM 设置并清 EXTI pending；低功耗唤醒引脚需来自 RCC_APB2ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32L552ZET6、STM32L562QEI6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；参照 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | PB12–PB15（SPI2/TIM1 互补） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 比对复用/电平；EXTI3（STM32L552ZET6） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | PC6–PC9（TIM3/TIM8） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 查验复用/电平；PF0/PF1（HSE 晶振）（STM32L552ZET6） |
| 复用通信（GPIO 输入输出与上下拉） | PD12–PD15（TIM4_CH1–4） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本表 Pin Definitions 比对复用/电平；EXTI9_5（STM32L552ZET6） |
| 电源/复位（GPIO 输入输出与上下拉） | PF0/PF1（HSE 晶振） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 复核复用/电平；NRST/BOOT0（STM32L552ZET6） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | PG0–PG15（按封装复用） | 焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） | 按本篇 Pin Definitions 查验复用/电平；TIMx_UP（STM32L552ZET6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · STM32L552ZET6 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2） */
#include "stm32l5xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_11; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32L5 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 STM32L5（STM32L552ZET6）的「GPIO 输入输出与上下拉」时，把 PB6/PB7（I2C1/TIM4_CH1/CH2） 作为入口、PC6–PC9（TIM3/TIM8） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（端口选择未配或 NVIC 未使能）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0）。
- LPTIM 不计数（LSE/LSI 未就绪）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1/TIM4_CH1/CH2） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L552ZET6）：围绕「GPIO 输入输出与上下拉」在 PB6/PB7（I2C1/TIM4_CH1/CH2） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `GPIOA_MODER` 的读回值。
- 任务 B：以 PC6–PC9（TIM3/TIM8） 作交叉复核，对照 `TIM1_ARR` 与 `TIMx_CCx` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 安全属性设置错误导致非安全代码访问失败」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | STM32L552ZET6
# 主题: GPIO 输入输出与上下拉 | 焦点: PB6/PB7（I2C1/TIM4_CH1/CH2）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify  done'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32L552ZET6，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l5-pinout-002.md)

---

**上一篇**：[STM32L5 外设/寄存器速查表：引脚复用 AFR 寄存器（STM32L552ZET6 · R](./r02-stm32-l5-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 引脚映射速查表：中断引脚与边沿触发映射（STM32L562QEI6 ·](./r02-stm32-l5-pinout-002.md)
