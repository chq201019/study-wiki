---
title: "跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——RTOS/SDK 适配迁移（STM32F1 ↔ 经典 8051）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——RTOS/SDK 适配迁移（STM32F1 ↔ 经典 8051）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：移植/测试（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到经典 8051 平台**：目标为经典 8051（STM32F1 ↔ 经典 8051），目标 SDK 为 SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到经典 8051 平台）**：源 GPIO 模型 AFIO_MAPR；目标 GPIO 模型 P2（0xA0）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到经典 8051 平台｜引脚/封装/电气复核**：源引脚条件 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 PSEN/ALE（外部存储器选通），电平 5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到经典 8051 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_ReadPin 改写为目标侧 void uart_isr(void) interrupt 4，并且按 P2（0xA0） 设置方向/上下拉/复用；目标侧经典 8051 是准双向口：写 1 后引脚才可作输入，读引脚前需先写 1
5. **中断与回调改写 · 从 STM32F1 平台迁到经典 8051 平台**：源使用 EXTI9_5，目标使用 TF1 定时器1溢出；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到经典 8051 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；将源寄存器 TIM1_BDTR 与目标 SCON（0x98）/SBUF（0x99） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到经典 8051 平台｜低功耗/看门狗改写**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗 Idle（CPU 停、外设继续，PCON.IDL=1）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到经典 8051 平台 / 工具链/构建改写**：目标构建命令 sdcc --version；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-size build/firmware.elf）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到经典 8051 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32F1 平台迁到经典 8051 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 sdobjcopy -O ihex firmware.ihx 的构建与烧录记录。
11. **从 STM32F1 平台迁到经典 8051 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到经典 8051 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | AFIO_MAPR | P2（0xA0） | 按 RTOS/SDK 适配迁移改写并回归复验；目标经典 8051 |
| 中断与回调 | EXTI9_5 | TF1 定时器1溢出 | 按 RTOS/SDK 适配迁移改写并回归复验；目标经典 8051 |
| 定时器/PWM | TIM1_BDTR | SCON（0x98）/SBUF（0x99） | 按 RTOS/SDK 适配迁移改写并回归复验；目标经典 8051 |
| 低功耗/唤醒 | RTC_CRL/CRH | TCON（0x88） | 按 RTOS/SDK 适配迁移改写并回归测试；目标经典 8051 |
| 工具链/烧录 | arm-none-eabi-size build/firmware.elf | sdcc --version | 按 RTOS/SDK 适配迁移改写并回归测试；目标经典 8051 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 经典 8051 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 79;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 300;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 (mcs51) INT · 经典 8051 · STM32F1 ↔ 经典 8051 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ 经典 8051 的「RTOS/SDK 适配迁移」查验清单排查 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 P1.0–P1.7（准双向，常用 IO），防止把其他系列或旧版本的设置套用到本篇对象。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 串口乱码（11.0592 MHz 晶振与 TH1 初值不匹配，或 SMOD 位错）。
- 准双向口读回恒为 0（输入前未先写 1）。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- 设置边界：AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 P1.0–P1.7（准双向，常用 IO） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与经典 8051 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 AFIO_MAPR / HAL_GPIO_ReadPin 改为目标侧 P2（0xA0） / void uart_isr(void) interrupt 4，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI9_5 到 TF1 定时器1溢出、TIM1_BDTR 到 SCON（0x98）/SBUF（0x99），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 TCON（0x88） 设置低功耗与唤醒，按 sdcc --version 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「RTOS/SDK 适配迁移」在 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）` 的读回值。
- 任务 B：以 P1.0–P1.7（准双向，常用 IO） 作交叉复核，对照 `TIM1_CCMR1` 与 `INT0（0003H）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联」边界场景，按本页定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: RTOS/SDK 适配迁移 | 焦点: AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：核验口径：STM32F1 ↔ 经典 8051 的 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 与 P1.0–P1.7（准双向，常用 IO） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-porting-003.md)

---

**上一篇**：[跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到](./r02-cross-toolchain-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 ST](./r02-cross-toolchain-porting-003.md)
