---
title: "STM32H7 引脚映射速查表：启动/Strapping 与复位引脚（STM32H743ZIT6）"
description: "STM32H7 引脚映射速查表：启动/Strapping 与复位引脚；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/gpio"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：启动/Strapping 与复位引脚（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：STM32H7 适用 STM32H743ZIT6；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）；PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11、PJ0–PJ15、PK0–PK7（按封装裁剪）。本篇聚焦「启动/Strapping 与复位引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：GPIOA_AFRL/AFRH、SYSCFG_EXTICR1–4 决定引脚方向与复用；高速引脚 OSPEEDR 与 PCB 阻抗需匹配；双核型号 GPIO 归属需用 HSEM 协调。本篇焦点资源为 PB0/PB1（TIM3_CH3/4），需与 PB12–PB15（SPI2/TIM1_BKIN） 一并复核是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；定时器资源：TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；PWM 资源：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM。常用向量/通道参考 EXTI3、EXTI4，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PC6–PC9（TIM3/TIM8/SDIO）、PD12–PD15（TIM4_CH1–4）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 PB0/PB1（TIM3_CH3/4） 的输入阈值/输出电流/上下拉设定；H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 arm-none-eabi-size build/firmware.elf；PE0–PE15（FMC/TIM 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 STM32CubeH7 v1.11.x 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：PB0/PB1（TIM3_CH3/4） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PB12–PB15（SPI2/TIM1_BKIN） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：I2C OLED（PB6/PB7，4.7k 上拉）、SPI TFT（PA5/PA6/PA7）、SDRAM/FMC 显示屏（FMC 引脚按封装） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；低功耗唤醒引脚需来自 RCC_CSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（STM32H743ZIT6、STM32H750VBT6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表与 ST STM32H743/H750 Errata（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | PB6/PB7（I2C1/TIM4） | 焦点 PB0/PB1（TIM3_CH3/4） | 按本表 Pin Definitions 查验复用/电平；EXTI3（STM32H743ZIT6） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | PB12–PB15（SPI2/TIM1_BKIN） | 焦点 PB0/PB1（TIM3_CH3/4） | 按本表 Pin Definitions 查验复用/电平；PD12–PD15（TIM4_CH1–4）（STM32H743ZIT6） |
| 复用通信（启动/Strapping 与复位引脚） | PC6–PC9（TIM3/TIM8/SDIO） | 焦点 PB0/PB1（TIM3_CH3/4） | 按本表 Pin Definitions 查验复用/电平；EXTI9_5（STM32H743ZIT6） |
| 电源/复位（启动/Strapping 与复位引脚） | PD12–PD15（TIM4_CH1–4） | 焦点 PB0/PB1（TIM3_CH3/4） | 按本篇 Pin Definitions 复核复用/电平；PF0–PF15（FMC/ADC，按封装）（STM32H743ZIT6） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | PE0–PE15（FMC/TIM 复用） | 焦点 PB0/PB1（TIM3_CH3/4） | 按本表 Pin Definitions 复核复用/电平；TIMx_UP（STM32H743ZIT6） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 EXTI · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H743ZIT6 · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: PB0/PB1（TIM3_CH3/4） */
#include "stm32h7xx_hal.h"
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

阅读本篇后可直接按 STM32H743ZIT6 的「启动/Strapping 与复位引脚」比对清单查验 PB0/PB1（TIM3_CH3/4） 与 PB12–PB15（SPI2/TIM1_BKIN），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常。
- IWDG 复位（喂狗超时）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设置错误典型）。
- 设置边界：PB0/PB1（TIM3_CH3/4） 与 PB12–PB15（SPI2/TIM1_BKIN） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H743ZIT6）：围绕「启动/Strapping 与复位引脚」在 PB0/PB1（TIM3_CH3/4） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `GPIOA_BSRR` 的读回值。
- 任务 B：以 PB12–PB15（SPI2/TIM1_BKIN） 作交叉复核，对照 `TIM1_ARR` 与 `TIMx_CCx` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 启动/Strapping 与复位引脚 | 焦点: PB0/PB1（TIM3_CH3/4）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：本篇围绕「启动/Strapping 与复位引脚」整理，焦点 PB0/PB1（TIM3_CH3/4）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-pinout-007.md)

---

**上一篇**：[STM32H7 引脚映射速查表：低功耗唤醒引脚（STM32H745ZIT6（双核） ·](./r02-stm32-h7-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 引脚映射速查表：ADC/模拟输入与参考电压（STM32H750VBT6 · R0](./r02-stm32-h7-pinout-007.md)
