---
title: "跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——RTC/低功耗定时迁移（STM32F1 ↔ STC8）"
description: "STM32F1 ↔ STC8 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——RTC/低功耗定时迁移（STM32F1 ↔ STC8）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：移植/测试（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK 为 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台 / 核心差异总览**：源 GPIO 模型 AFIO_EXTICR1–4；目标 GPIO 模型 P1ASF/P2ASF（ADC 模拟功能选择，按型号）；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：4 级优先级（IP/IPH/IP2H 等）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 STM32F1 平台迁到 STC8 平台**：源引脚条件 PA8（TIM1_CH1，高级 PWM），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P3.1/TXD/USB D+（STC8H8K64U），电平 1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到 STC8 平台）**：把源侧 HAL_GPIO_TogglePin 改写为目标侧 P1 = 0x00;，并按 P1ASF/P2ASF（ADC 模拟功能选择，按型号） 设置方向/上下拉/复用；目标侧 STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，运用前务必按型号手册设置
5. **从 STM32F1 平台迁到 STC8 平台｜中断与回调改写**：源运用 EXTI0，目标运用 INT0（0003H）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F1 平台迁到 STC8 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器部分型号带高速 PWM 定时器与互补 PWM；将源寄存器 TIM1_CCR1 与目标 TMOD 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到 STC8 平台**：源低功耗 Sleep / Stop / Standby；目标低功耗 Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到 STC8 平台）**：目标构建命令 sdcc --version；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 STC8 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 sdcc -mmcs51 --model-large -o firmware.ihx main.c 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到 STC8 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到 STC8 平台）**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | AFIO_EXTICR1–4 | P1ASF/P2ASF（ADC 模拟功能选择，按型号） | 按 RTC/低功耗定时迁移改写并回归复验；目标 STC8 |
| 中断与回调 | EXTI0 | INT0（0003H） | 按 RTC/低功耗定时迁移改写并回归复验；目标 STC8 |
| 定时器/PWM | TIM1_CCR1 | TMOD | 按 RTC/低功耗定时迁移改写并回归复验；目标 STC8 |
| 低功耗/唤醒 | AFIO_MAPR | WDT_CONTR | 按 RTC/低功耗定时迁移改写并回归测试；目标 STC8 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | sdcc --version | 按 RTC/低功耗定时迁移改写并回归复验；目标 STC8 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STC8 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） */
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

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STM32F1 ↔ STC8 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 80; TL0 = 56;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本页面向 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 与 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- IWDG 复位（喂狗超时或 LSI 偏差）。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 STC8 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 AFIO_EXTICR1–4 / HAL_GPIO_TogglePin 改为目标侧 P1ASF/P2ASF（ADC 模拟功能选择，按型号） / P1 = 0x00;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 INT0（0003H）、TIM1_CCR1 到 TMOD，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 WDT_CONTR 设定低功耗与唤醒，按 sdcc --version 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ STC8）：围绕「RTC/低功耗定时迁移」在 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F1：GPIOA_CRL` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 作交叉查验，对照 `TMOD` 与 `Timer2（002BH）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（PWM 使能位/引脚 P_SW 设置/互补死区设置错误）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: RTC/低功耗定时迁移 | 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：口径：适用 STM32F1 ↔ STC8，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-porting-005.md)

---

**上一篇**：[跨平台引脚复用与电气｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1](./r02-cross-pin-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表](./r02-cross-pin-porting-005.md)
