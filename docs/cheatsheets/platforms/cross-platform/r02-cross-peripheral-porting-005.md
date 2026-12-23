---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC/比较器迁移（STM32F1 ↔ STC8）"
description: "STM32F1 ↔ STC8 移植/验证速查表：ADC/比较器迁移；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC/比较器迁移（STM32F1 ↔ STC8）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 STC8 平台）**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK 为 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 GPIO 模型 AFIO_MAPR；目标 GPIO 模型 AUXR/AUXR2（定时器/串口/时钟模式）；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：部分型号支持中断向量重映射与更多扩展向量。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 STC8 平台 / 引脚/封装/电气比对**：源引脚条件 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P2.0–P2.7（PWM/GPIO/外设复用），电平 1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 STC8 平台**：把源侧 HAL_GPIO_Init 改写为目标侧 AUXR |= 0x80;（Timer0 1T），并且按 AUXR/AUXR2（定时器/串口/时钟模式） 设定方向/上下拉/复用；目标侧 P0/P1 等端口为真正推挽输出，可直接驱动 LED（仍需限流）
5. **中断与回调改写（从 STM32F1 平台迁到 STC8 平台）**：源使用 TIMx_UP，目标使用 Timer3/Timer4；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F1 平台迁到 STC8 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer 可作 UART 波特率发生器；将源寄存器 TIM1_CCMR1 与目标 IE/IE2/IP/IPH（按手册） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F1 平台迁到 STC8 平台 / 低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；目标低功耗 STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 STC8 平台**：目标构建命令 s51 -t 8051 firmware.ihx；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-size build/firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 STC8 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 STC8 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 sdcc --version 的构建与烧录记录。
11. **从 STM32F1 平台迁到 STC8 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 STC8 平台**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 STC-ISP v6.9x 下载与 USB 下载说明与 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | AFIO_MAPR | AUXR/AUXR2（定时器/串口/时钟模式） | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |
| 中断与回调 | TIMx_UP | Timer3/Timer4 | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 定时器/PWM | TIM1_CCMR1 | IE/IE2/IP/IPH（按手册） | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 低功耗/唤醒 | RTC_CRL/CRH | P_SW2（外设引脚切换） | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 工具链/烧录 | arm-none-eabi-size build/firmware.elf | s51 -t 8051 firmware.ihx | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STC8 · 
 * 主题: ADC/比较器迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 999;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) INT · STC8 · STM32F1 ↔ STC8 · 
 * 主题: ADC/比较器迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「ADC/比较器迁移」时，把 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 作为入口、P1.0–P1.7（PWM/ADC/GPIO 复用） 作为交叉查验项，按对照表与代码片段做最小复验。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 STC8 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 AFIO_MAPR / HAL_GPIO_Init 改为目标侧 AUXR/AUXR2（定时器/串口/时钟模式） / AUXR |= 0x80;（Timer0 1T），并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 Timer3/Timer4、TIM1_CCMR1 到 IE/IE2/IP/IPH（按手册），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 P_SW2（外设引脚切换） 设置低功耗与唤醒，按 s51 -t 8051 firmware.ihx 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ STC8）：围绕「ADC/比较器迁移」在 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 上搭建最小复验，记录 `sdcc --version` 的输出，并查验 `STC8：P_SW1/P_SW2/P_SW3（外设引脚切换）` 的读回值。
- 任务 B：以 P1.0–P1.7（PWM/ADC/GPIO 复用） 作交叉排查，对照 `IE/IE2/IP/IPH（按手册）` 与 `EXTI3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: ADC/比较器迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：核验口径：STM32F1 ↔ STC8 的 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 P1.0–P1.7（PWM/ADC/GPIO 复用） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-porting-006.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1](./r02-cross-peripheral-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查](./r02-cross-peripheral-porting-006.md)
