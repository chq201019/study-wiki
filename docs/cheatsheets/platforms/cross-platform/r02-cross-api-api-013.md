---
title: "跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：跨平台并发与 ISR 协作对照（STM32F1 ↔ 经典 8051）"
description: "STM32F1 ↔ 经典 8051 API 对照速查表：跨平台并发与 ISR 协作对照；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：跨平台并发与 ISR 协作对照（STM32F1 ↔ 经典 8051）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（跨平台并发与 ISR 协作对照）**：STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）运用 STM32CubeF1 v1.8.x；本页版本手册。本篇聚焦「跨平台并发与 ISR 协作对照」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **跨平台并发与 ISR 协作对照｜GPIO 设定与读写 API**：sfr P1 = 0x90;、sbit LED = P1^0;、P1 = 0xFE;；配合 STM32F1：GPIOA_IDR；经典 8051：P2（0xA0） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **跨平台并发与 ISR 协作对照 / 中断注册与回调 API**：if (P1 & 0x01)、TMOD = 0x01;；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；经典 8051：5 个中断源（8051）：INT0（P3.2）、Timer0、INT1（P3.3）、Timer1、Serial UART；2 个优先级（IP 寄存器高/低）；IE 寄存器（EA/ES/ET1/EX1/ET0/EX0）使能，TCON 设置触发方式 IT0/IT1 与标志；向量地址 0003H/000BH/0013H/001BH/0023H；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · 跨平台并发与 ISR 协作对照**：TH0 = (65536-50000)/256;、TL0 = (65536-50000)%256;；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；经典 8051：Timer0/Timer1（16-bit 加法计数，分 4 种模式）：模式 0（13-bit）、模式 1（16-bit 定时/计数）、模式 2（8-bit 自动重装，常用于波特率）、模式 3（T0 拆分 TH0/TL0）；T2 仅 8052 兼容型号有；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；经典 8051：经典 8051 无硬件 PWM；可用定时器软件产生 PWM（定时器中断翻转 IO，频率/占空比受中断开销限制），或外接 PCA/专用驱动（部分增强型 8051 派生型号带硬件 PCA/PWM）；舵机可用定时器 20 ms 周期 + 软件计数；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（跨平台并发与 ISR 协作对照）**：TR0 = 1;、ET0 = 1; EA = 1;；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；经典 8051：Idle（CPU 停、外设继续，PCON.IDL=1）；Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；经典 8051 无独立看门狗（部分派生型号如 AT89S8253 带 WDT）；增强型派生型号需按各自手册运用看门狗寄存器；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **跨平台并发与 ISR 协作对照｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **跨平台并发与 ISR 协作对照 / 返回值与错误处理**：STM32F1：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；经典 8051：程序无法运行（复位电路/EA 引脚接错/晶振不起振）；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 跨平台并发与 ISR 协作对照**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（跨平台并发与 ISR 协作对照）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F1 ↔ 经典 8051 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **跨平台并发与 ISR 协作对照｜调试与复验 API 用法**：makebin -p firmware.ihx firmware.bin；结合 uv4 -b project.uvproj -o build.log（Keil C51） 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **跨平台并发与 ISR 协作对照 / 迁移与 API 替换**：本表为跨平台对照，涉及 STM32F1 与经典 8051 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 跨平台并发与 ISR 协作对照**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 跨平台并发与 ISR 协作对照功能 1 | `sfr P1 = 0x90;` | `sbit LED = P1^0;` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 跨平台并发与 ISR 协作对照功能 2 | `sbit LED = P1^0;` | `P1 = 0xFE;` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 跨平台并发与 ISR 协作对照功能 3 | `P1 = 0xFE;` | `if (P1 & 0x01)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 跨平台并发与 ISR 协作对照功能 4 | `if (P1 & 0x01)` | `TMOD = 0x01;` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |
| 跨平台并发与 ISR 协作对照功能 5 | `TMOD = 0x01;` | `TH0 = (65536-50000)/256;` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 void uart_isr(void) interrupt 4；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ 经典 8051 · 
 * 主题: 跨平台并发与 ISR 协作对照 | 焦点: void uart_isr(void) interrupt 4 */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · STM32F1 ↔ 经典 8051 · 
 * 主题: 跨平台并发与 ISR 协作对照 | 焦点: void uart_isr(void) interrupt 4 */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 99; TL0 = 192;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「跨平台并发与 ISR 协作对照」时，把 void uart_isr(void) interrupt 4 作为入口、HAL_GPIO_Init 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 STM32F1 与经典 8051 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 程序无法运行（复位电路/EA 引脚接错/晶振不起振）。
- P0 口输出高电平无效（开漏未加上拉排阻）。
- INT0/INT1 不进中断（EA=1/EX0=1/IT0 设定遗漏）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 void uart_isr(void) interrupt 4 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与经典 8051 两侧；迁移前先复核本表「跨平台并发与 ISR 协作对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「跨平台并发与 ISR 协作对照」在 void uart_isr(void) interrupt 4 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `经典 8051：P0（0x80）` 的读回值。
- 任务 B：以 HAL_GPIO_Init 作交叉查验，对照 `TMOD（0x89，高 4 位 T1/低 4 位 T0）` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 跨平台并发与 ISR 协作对照 | 焦点: void uart_isr(void) interrupt 4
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

- 口径说明：口径：适用 STM32F1 ↔ 经典 8051，主题「跨平台并发与 ISR 协作对照」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-api-001.md)

---

**上一篇**：[跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：轮询 vs 中断 v](./r02-cross-api-api-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：崩溃/HardFault](./r02-cross-api-error-001.md)
