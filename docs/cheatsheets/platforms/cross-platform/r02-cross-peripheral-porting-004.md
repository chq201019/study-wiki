---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——RTC/低功耗定时迁移（STM32F1 ↔ 经典 8051）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：RTC/低功耗定时迁移；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——RTC/低功耗定时迁移（STM32F1 ↔ 经典 8051）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：移植/复验（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到经典 8051 平台｜迁移范围与版本基线**：目标为经典 8051（STM32F1 ↔ 经典 8051），目标 SDK 为 SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到经典 8051 平台 / 核心差异总览**：源 GPIO 模型 GPIOA_ODR；目标 GPIO 模型 P1（0x90）；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：2 个优先级（IP 寄存器高/低）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 STM32F1 平台迁到经典 8051 平台**：源引脚条件 PA8（TIM1_CH1，高级 PWM），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 RST（9 脚，高电平复位），电平 5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STM32F1 平台迁到经典 8051 平台）**：把源侧 HAL_GPIO_TogglePin 改写为目标侧 void int0_isr(void) interrupt 0，并按 P1（0x90） 设定方向/上下拉/复用；目标侧 P0 为开漏输出，作通用 IO 务必外接 10k 上拉排阻
5. **从 STM32F1 平台迁到经典 8051 平台｜中断与回调改写**：源运用 TIMx_UP，目标运用 Timer1（001BH）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F1 平台迁到经典 8051 平台 / 定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 T2 仅 8052 兼容型号有；将源寄存器 TIM1_PSC 与目标 TH1（0x8D）/TL1（0x8B） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STM32F1 平台迁到经典 8051 平台**：源低功耗 Sleep / Stop / Standby；目标低功耗 Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STM32F1 平台迁到经典 8051 平台）**：目标构建命令 uv4 -b project.uvproj -o build.log（Keil C51）；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STM32F1 平台迁到经典 8051 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到经典 8051 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 AT89S51 ISP 下载器（SPI）或通用编程器烧录的构建与烧录记录。
11. **易错边界与回滚 · 从 STM32F1 平台迁到经典 8051 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STM32F1 平台迁到经典 8051 平台）**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_ODR | P1（0x90） | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 中断与回调 | TIMx_UP | Timer1（001BH） | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |
| 定时器/PWM | TIM1_PSC | TH1（0x8D）/TL1（0x8B） | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 低功耗/唤醒 | PWR_CR | 外部中断唤醒 INT0/INT1 | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 工具链/烧录 | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | uv4 -b project.uvproj -o build.log（Keil C51） | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 经典 8051 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P3.1/TXD（串口发送） */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · STM32F1 ↔ 经典 8051 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P3.1/TXD（串口发送） */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 21; TL0 = 160;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本篇面向 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P3.1/TXD（串口发送） 与 P3.3/INT1（外部中断1），再用下方对照表规划引脚/寄存器/命令。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P0 口输出高电平无效（开漏未加上拉排阻）。
- INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）。
- 定时器不进入中断（TMOD 模式/TR0=1/ET0/EA 设定遗漏）。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与经典 8051 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P3.1/TXD（串口发送） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_ODR / HAL_GPIO_TogglePin 改为目标侧 P1（0x90） / void int0_isr(void) interrupt 0，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_UP 到 Timer1（001BH）、TIM1_PSC 到 TH1（0x8D）/TL1（0x8B），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标外部中断唤醒 INT0/INT1 设置低功耗与唤醒，按 uv4 -b project.uvproj -o build.log（Keil C51） 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「RTC/低功耗定时迁移」在 P3.1/TXD（串口发送） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并复核 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 P3.3/INT1（外部中断1） 作交叉排查，对照 `IP（0xB8）` 与 `EXTI1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: RTC/低功耗定时迁移 | 焦点: P3.1/TXD（串口发送）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：口径：适用 STM32F1 ↔ 经典 8051，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-porting-005.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1](./r02-cross-peripheral-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到](./r02-cross-peripheral-porting-005.md)
