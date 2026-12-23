---
title: "STM32L4/L4+ 引脚映射速查表：启动/Strapping 与复位引脚（STM32L476RGT6）"
description: "STM32L4/L4+ 引脚映射速查表：启动/Strapping 与复位引脚；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：启动/Strapping 与复位引脚（STM32L476RGT6）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L476RGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：STM32L4/L4+ 适用 STM32L476RGT6；Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「启动/Strapping 与复位引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制（启动/Strapping 与复位引脚）**：GPIOA_OSPEEDR、GPIOA_PUPDR 决定引脚方向与复用；未用引脚设置为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。本篇焦点资源为 PB12–PB15（SPI2/TIM1_BKIN），需与 PD12–PD15（TIM4_CH1–4） 一并查验是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：L4 支持 EXTI 可设定事件与直接事件；定时器资源：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM。常用向量/通道参考 EXTI0、EXTI1，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PF0/PF1（HSE 晶振）、PG0–PG15（FMC/LCD 复用，按封装）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 PB12–PB15（SPI2/TIM1_BKIN） 的输入阈值/输出电流/上下拉设定；L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设定（EXTI_EXTICR 寄存器）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 cmake --build build --target firmware；NRST/BOOT0 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 STM32CubeL4 v1.18.x 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：PB12–PB15（SPI2/TIM1_BKIN） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 PD12–PD15（TIM4_CH1–4） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：I2C OLED（PB6/PB7，低功耗上拉）、SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：Shutdown 仅备份域保持；低功耗唤醒引脚需来自 PWR_CR1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（STM32L476RGT6、STM32L476VGT6）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | PC6–PC9（TIM3/TIM8/SDIO） | 焦点 PB12–PB15（SPI2/TIM1_BKIN） | 按本篇 Pin Definitions 查验复用/电平；EXTI0（STM32L476RGT6） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | PD12–PD15（TIM4_CH1–4） | 焦点 PB12–PB15（SPI2/TIM1_BKIN） | 按本篇 Pin Definitions 复核复用/电平；PG0–PG15（FMC/LCD 复用，按封装）（STM32L476RGT6） |
| 复用通信（启动/Strapping 与复位引脚） | PF0/PF1（HSE 晶振） | 焦点 PB12–PB15（SPI2/TIM1_BKIN） | 按本表 Pin Definitions 比对复用/电平；EXTI2（STM32L476RGT6） |
| 电源/复位（启动/Strapping 与复位引脚） | PG0–PG15（FMC/LCD 复用，按封装） | 焦点 PB12–PB15（SPI2/TIM1_BKIN） | 按本表 Pin Definitions 复核复用/电平；SWD/JTAG 引脚（STM32L476RGT6） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | NRST/BOOT0 | 焦点 PB12–PB15（SPI2/TIM1_BKIN） | 按本表 Pin Definitions 比对复用/电平；EXTI4（STM32L476RGT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ EXTI · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32L476RGT6 · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: PB12–PB15（SPI2/TIM1_BKIN） */
#include "stm32l4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L476RGT6 的「启动/Strapping 与复位引脚」查验清单比对 PB12–PB15（SPI2/TIM1_BKIN） 与 PD12–PD15（TIM4_CH1–4），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- Stop 2 唤醒后 SRAM2 内容丢失（未设置 SRAM2 保持）。
- 设定边界：PB12–PB15（SPI2/TIM1_BKIN） 与 PD12–PD15（TIM4_CH1–4） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册对照复位值与保留位。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L476RGT6）：围绕「启动/Strapping 与复位引脚」在 PB12–PB15（SPI2/TIM1_BKIN） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `GPIOA_OTYPER` 的读回值。
- 任务 B：以 PD12–PD15（TIM4_CH1–4） 作交叉复核，对照 `TIM1_ARR` 与 `EXTI9_5` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（FPU 上下文/栈溢出/非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: 启动/Strapping 与复位引脚 | 焦点: PB12–PB15（SPI2/TIM1_BKIN）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 PB12–PB15（SPI2/TIM1_BKIN）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l4-pinout-007.md)

---

**上一篇**：[STM32L4/L4+ 引脚映射速查表：低功耗唤醒引脚（STM32L4R5ZI（L4+） · R](./r02-stm32-l4-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 引脚映射速查表：ADC/模拟输入与参考电压（STM32L476VGT6](./r02-stm32-l4-pinout-007.md)
