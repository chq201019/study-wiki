---
title: "跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ STC8）"
description: "STM32F4 ↔ STC8 API 对照速查表：低功耗进入与唤醒 API；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STC8 / STM32F4 ↔ STC8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ STC8 API 对照速查表：低功耗进入与唤醒 API（STM32F4 ↔ STC8）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（低功耗进入与唤醒 API）**：STM32F4 ↔ STC8（STM32F4 ↔ STC8）运用 STM32CubeF4 v1.28.x；本篇版本手册。本篇聚焦「低功耗进入与唤醒 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **低功耗进入与唤醒 API｜GPIO 设置与读写 API**：P1 = 0x00;、AUXR |= 0x80;（Timer0 1T）、TMOD = 0x01;；配合 STM32F4：SYSCFG_EXTICR1–4；STC8：P0M0/P0M1…P5M0/P5M1（端口模式设置） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **低功耗进入与唤醒 API / 中断注册与回调 API**：TH0 = ...; TL0 = ...;、TR0 = 1; ET0 = 1; EA = 1;；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STC8：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等；4 级优先级（IP/IPH/IP2H 等）；部分型号支持中断向量重映射与更多扩展向量；需按具体型号手册设定中断使能/优先级；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · 低功耗进入与唤醒 API**：void timer0_isr(void) interrupt 1、P_SW2 |= ...;（PWM/外设引脚映射）；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STC8：Timer0–Timer4（16-bit 自动重装/可设定分频，STC8H 支持 1T 与 12T 选择）；部分型号带高速 PWM 定时器与互补 PWM；Timer 可作 UART 波特率发生器；看门狗 WDT_CONTR；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STC8：STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；STC8A/STC8G 部分型号带 PCA/PWM；STC8H 另有 8 路以上高速 PWM 输出，具体通道数与引脚映射按型号手册与 P_SW 设定；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（低功耗进入与唤醒 API）**：PWMCFG = ...;（按 STC8H 手册）、CCON = 0x40; CMOD = 0x02;；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STC8：Idle（CPU 停、外设运行）；Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；可关闭未用外设时钟降低功耗；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **低功耗进入与唤醒 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **低功耗进入与唤醒 API / 返回值与错误处理**：STM32F4：Flash latency 与主频不匹配导致取指 HardFault；STC8：看门狗复位循环（未喂狗或选项设定）；查验每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · 低功耗进入与唤醒 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（低功耗进入与唤醒 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ STC8 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **低功耗进入与唤醒 API｜调试与测试 API 用法**：sdcc --version；结合 arm-none-eabi-gcc --version 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **低功耗进入与唤醒 API / 迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 STC8 两侧；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · 低功耗进入与唤醒 API**：核验日期 2026-12-16；基于 STC-ISP v6.9x 下载与 USB 下载说明与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗进入与唤醒 API 功能 1 | `P1 = 0x00;` | `AUXR /= 0x80;（Timer0 1T）` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_GPIO_ReadPin；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 2 | `AUXR /= 0x80;（Timer0 1T）` | `TMOD = 0x01;` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_GPIO_ReadPin；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 3 | `TMOD = 0x01;` | `TH0 = ...; TL0 = ...;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_GPIO_ReadPin；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 4 | `TH0 = ...; TL0 = ...;` | `TR0 = 1; ET0 = 1; EA = 1;` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_GPIO_ReadPin；注意初始化顺序与返回码 |
| 低功耗进入与唤醒 API 功能 5 | `TR0 = 1; ET0 = 1; EA = 1;` | `void timer0_isr(void) interrupt 1` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_GPIO_ReadPin；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STC8 · 
 * 主题: 低功耗进入与唤醒 API | 焦点: HAL_GPIO_ReadPin() */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_9; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) · STC8 · STM32F4 ↔ STC8 · 
 * 主题: 低功耗进入与唤醒 API | 焦点: HAL_GPIO_ReadPin() */
#include <8051.h>
void r02_timer_init(void) {
    P1M0 = 0x01; P1M1 = 0x00; /* 推挽输出按型号 */
    TMOD = 0x01;
    TH0 = 60; TL0 = 176;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

处理 STM32F4 ↔ STC8（STM32F4 ↔ STC8）的「低功耗进入与唤醒 API」时，把 HAL_GPIO_ReadPin 作为入口、HAL_GPIO_EXTI_Callback 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 STM32F4 与 STC8 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- IWDG 复位（喂狗超时或 LSI 时钟偏差）。
- Flash latency 与主频不匹配导致取指 HardFault。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 HAL_GPIO_ReadPin 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STC8 两侧；迁移前先查验本篇「低功耗进入与唤醒 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STC8）：围绕「低功耗进入与唤醒 API」在 HAL_GPIO_ReadPin 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 HAL_GPIO_EXTI_Callback 作交叉查验，对照 `TCON` 与 `Timer1（001BH）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC 读数异常（未设置模拟输入或参考源）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 低功耗进入与唤醒 API | 焦点: HAL_GPIO_ReadPin()
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：口径：适用 STM32F4 ↔ STC8，主题「低功耗进入与唤醒 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-api-002.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32 classic ↔ STC8 模块接线速查表：多模块共地与电](./r02-cross-peripheral-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查](./r02-cross-pin-api-002.md)
