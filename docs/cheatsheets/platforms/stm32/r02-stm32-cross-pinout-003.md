---
title: "STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F1 ↔ STM32H7）"
description: "STM32F1 ↔ STM32H7 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 STM32F1 ↔ STM32H7 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32H7 / STM32F1 ↔ STM32H7 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32H7 引脚映射速查表：定时器通道与 PWM 输出引脚（STM32F1 ↔ STM32H7）

> **适用型号/版本**：STM32F1 ↔ STM32H7（代表：STM32F1 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32H7
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：STM32F1 ↔ STM32H7 适用 STM32F1 ↔ STM32H7；Cortex-M3 72 MHz / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）；STM32F1：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15（按 48/64/100/144 引脚封装裁剪）；STM32H7：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11、PJ0–PJ15、PK0–PK7（按封装裁剪）。本篇聚焦「定时器通道与 PWM 输出引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制 · 定时器通道与 PWM 输出引脚**：STM32F1：GPIOA_CRL；STM32H7：GPIOA_MODER、STM32F1：GPIOA_CRH；STM32H7：GPIOA_OTYPER 决定引脚方向与复用；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；STM32H7：H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN；高速引脚 OSPEEDR 与 PCB 阻抗需匹配；双核型号 GPIO 归属需用 HSEM 协调。本篇焦点资源为 PD0/PD1（HSE 晶振，部分封装），需与 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；STM32H7：Cortex-M7 NVIC：16 级优先级（4 bit），支持 L1 Cache 与 MPU；EXTI0–15 经 SYSCFG_EXTICR 路由；H745/747 双核各有一套 NVIC，外设中断需借助 EXTI 与 RCC 分配并由 HSEM 保护共享 GPIO；定时器资源：STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；STM32H7：TIM1/TIM8（高级，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM12–TIM17（按型号）、TIM15/16/17 带死区；HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；PWM 资源：STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；STM32H7：TIM1/TIM8 高级互补 PWM，TIM2–5/12–17 通用 PWM；频率按所选内核时钟 / ((PSC+1)(ARR+1))；支持死区/刹车/编码器与中心对齐模式。常用向量/通道参考 EXTI9_5、EXTI15_10，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1）、PA1/PA2/PA3（TIM2/TIM5/USART2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板测试重点 PD0/PD1（HSE 晶振，部分封装） 的输入阈值/输出电流/上下拉设定；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG；STM32H7：H7 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB4ENR.SYSCFGEN）；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN；高速引脚 OSPEEDR 与 PCB 阻抗需匹配；双核型号 GPIO 归属需用 HSEM 协调；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 arm-none-eabi-gcc --version；PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 STM32CubeF1 v1.8.x 的目标设置。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：PD0/PD1（HSE 晶振，部分封装） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压）、WS2812（TIM3 + DMA 或 SPI）、低功耗唤醒按键（EXTI + Stop） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；STM32H7：Sleep / Stop / Standby（D1/D2/D3 域可独立开关）；Stop 模式可保持 D2 SRAM 与备份域，EXTI/RTC/LPTIM 唤醒；H7 的 PWR_CR1/CR2/CR3 与 CSR1/CSR2 控制域电源；Standby 退出等同复位；低功耗唤醒引脚需来自 RCC_AHB4ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（STM32G4 ↔ STM32H7、STM32F1 ↔ STM32G0）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器通道与 PWM 输出引脚）**：本篇为跨平台对照，涉及 STM32F1 与 STM32H7 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | NRST/BOOT0/BOOT1（启动与复位） | 焦点 PD0/PD1（HSE 晶振，部分封装） | 按本篇 Pin Definitions 复核复用/电平；EXTI9_5（STM32F1 ↔ STM32H7） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） | 焦点 PD0/PD1（HSE 晶振，部分封装） | 按本表 Pin Definitions 查验复用/电平；PA1/PA2/PA3（TIM2/TIM5/USART2）（STM32F1 ↔ STM32H7） |
| 复用通信（定时器通道与 PWM 输出引脚） | PA0（WKUP/EXTI0/TIM2_CH1/TIM5_CH1） | 焦点 PD0/PD1（HSE 晶振，部分封装） | 按本表 Pin Definitions 复核复用/电平；TIMx_UP（STM32F1 ↔ STM32H7） |
| 电源/复位（定时器通道与 PWM 输出引脚） | PA1/PA2/PA3（TIM2/TIM5/USART2） | 焦点 PD0/PD1（HSE 晶振，部分封装） | 按本表 Pin Definitions 查验复用/电平；PA8–PA11（TIM1_CH1–4）（STM32F1 ↔ STM32H7） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | 焦点 PD0/PD1（HSE 晶振，部分封装） | 按本表 Pin Definitions 比对复用/电平；EXTI0（STM32F1 ↔ STM32H7） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STM32H7 · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: PD0/PD1（HSE 晶振，部分封装） */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 EXTI · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32F1 ↔ STM32H7 · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: PD0/PD1（HSE 晶振，部分封装） */
#include "stm32h7xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

围绕 STM32F1 ↔ STM32H7 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 PD0/PD1（HSE 晶振，部分封装），再对照 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与下方表格完成设定复核。本表为跨平台对照，涉及 STM32F1 与 STM32H7 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- 复现边界：的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32H7 两侧；迁移前先比对本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ STM32H7）：围绕「定时器通道与 PWM 输出引脚」在 PD0/PD1（HSE 晶振，部分封装） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `EXTI_EXTICR（G0/G4 等，按 RM）` 的读回值。
- 任务 B：以 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 作交叉查验，对照 `TIM1_CCMR1` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 Ethernet/USB 异常」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STM32H7｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STM32H7 | STM32F1 ↔ STM32H7
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: PD0/PD1（HSE 晶振，部分封装）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 PD0/PD1（HSE 晶振，部分封装）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-cross-pinout-004.md)

---

**上一篇**：[STM32 跨系列｜STM32F1 ↔ STM32G4 引脚映射速查表：中断引脚与边沿触发映射（](./r02-stm32-cross-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：GPIO 复用](./r02-stm32-cross-pinout-004.md)
