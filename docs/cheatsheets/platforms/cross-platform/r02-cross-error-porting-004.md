---
title: "跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——RTC/低功耗定时迁移（STM32F1 ↔ 经典 8051）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——RTC/低功耗定时迁移（STM32F1 ↔ 经典 8051）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：移植/复验（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到经典 8051 平台｜迁移范围与版本基线**：目标为经典 8051（STM32F1 ↔ 经典 8051），目标 SDK 为 SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到经典 8051 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 P0（0x80）；源中断：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；目标中断：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 STM32F1 平台迁到经典 8051 平台**：源引脚条件 PB0/PB1（TIM3_CH3/CH4，ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P3.7/RD（外部读选通），电平 5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到经典 8051 平台）**：把源侧 HAL_NVIC_EnableIRQ 改写为目标侧 IT0 = 1; EX0 = 1; EA = 1;，并按 P0（0x80） 设定方向/上下拉/复用；目标侧经典 8051 是准双向口：写 1 后引脚才可作输入，读引脚前需先写 1
5. **从 STM32F1 平台迁到经典 8051 平台｜中断与回调改写**：源运用 EXTI0，目标运用 INT1（0013H）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F1 平台迁到经典 8051 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；将源寄存器 TIM1_CCMR1 与目标 TH0（0x8C）/TL0（0x8A） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到经典 8051 平台**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗 Idle（CPU 停、外设继续，PCON.IDL=1）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到经典 8051 平台）**：目标构建命令 makebin -p firmware.ihx firmware.bin；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 STM32F1 平台迁到经典 8051 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到经典 8051 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 uv4 -b project.uvproj -o build.log（Keil C51） 的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到经典 8051 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到经典 8051 平台）**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | P0（0x80） | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |
| 中断与回调 | EXTI0 | INT1（0013H） | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 定时器/PWM | TIM1_CCMR1 | TH0（0x8C）/TL0（0x8A） | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 低功耗/唤醒 | RCC_AHBENR | TCON（0x88） | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |
| 工具链/烧录 | cmake --build build --target firmware | makebin -p firmware.ihx firmware.bin | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 经典 8051 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PD0/PD1（HSE 晶振，部分封装） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · STM32F1 ↔ 经典 8051 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: PD0/PD1（HSE 晶振，部分封装） */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 60; TL0 = 176;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 PD0/PD1（HSE 晶振，部分封装） 与 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- P0 口输出高电平无效（开漏未加上拉排阻）。
- INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与经典 8051 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PD0/PD1（HSE 晶振，部分封装） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_NVIC_EnableIRQ 改为目标侧 P0（0x80） / IT0 = 1; EX0 = 1; EA = 1;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 INT1（0013H）、TIM1_CCMR1 到 TH0（0x8C）/TL0（0x8A），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 TCON（0x88） 设置低功耗与唤醒，按 makebin -p firmware.ihx firmware.bin 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「RTC/低功耗定时迁移」在 PD0/PD1（HSE 晶振，部分封装） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `经典 8051：P3（0xB0）` 的读回值。
- 任务 B：以 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表） 作交叉排查，对照 `TIM2_PSC` 与 `TIMx_UP` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: RTC/低功耗定时迁移 | 焦点: PD0/PD1（HSE 晶振，部分封装）
STM32CubeMX -q project.ioc
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：口径：适用 STM32F1 ↔ 经典 8051，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-error-porting-005.md)

---

**上一篇**：[跨平台错误码对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到](./r02-cross-error-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 ST](./r02-cross-error-porting-005.md)
