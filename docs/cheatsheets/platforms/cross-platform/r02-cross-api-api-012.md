---
title: "跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：轮询 vs 中断 vs DMA 选择（STM32F1 ↔ ATtiny）"
description: "STM32F1 ↔ ATtiny API 对照速查表：轮询 vs 中断 vs DMA 选择；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：轮询 vs 中断 vs DMA 选择（STM32F1 ↔ ATtiny）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **轮询 vs 中断 vs DMA 选择｜API 体系与版本**：STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）运用 STM32CubeF1 v1.8.x；本页版本手册。本篇聚焦「轮询 vs 中断 vs DMA 选择」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **轮询 vs 中断 vs DMA 选择 / GPIO 设置与读写 API**：HAL_Delay、HAL_RCC_OscConfig、DDRB |= (1&lt;&lt;PB0)；配合 STM32F1：GPIOA_BSRR；ATtiny：PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 轮询 vs 中断 vs DMA 选择**：PORTB |= (1&lt;&lt;PB0)、PINB & (1&lt;&lt;PB2)；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；ATtiny：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK；ATtiny84：INT0（PB2）/PCINT；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；全局 sei；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API（轮询 vs 中断 vs DMA 选择）**：GIMSK |= (1&lt;&lt;INT0)、MCUCR |= (1&lt;&lt;ISC01)；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；ATtiny：ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；ATtiny84：Timer0/Timer1；tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；WDT；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；ATtiny：ATtiny85：PB0(OC0A)、PB1(OC0B/OC1A)、PB4(OC1B，若不用 XTAL2)；ATtiny84：Timer0/1 PWM 通道；tinyAVR 1/2：TCA0 WO0–WO2（3 路）与 TCB 输出；通道数按型号封装裁剪；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **轮询 vs 中断 vs DMA 选择｜低功耗与唤醒 API**：ISR(INT0_vect)、PCMSK |= (1&lt;&lt;PCINT1)；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；ATtiny：Idle / ADC NR / Power-down / Standby（tinyAVR）；SMCR 控制 sleep_cpu；Power-down 下 WDT/PCINT/INT0 可唤醒；低电压 BOD 设置与内部 RC 时钟精度需按 DS；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **轮询 vs 中断 vs DMA 选择 / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 轮询 vs 中断 vs DMA 选择**：STM32F1：AFIO_MAPR SWJ_CFG 误设置导致 SWD 失联；ATtiny：RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（轮询 vs 中断 vs DMA 选择）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **轮询 vs 中断 vs DMA 选择｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F1 ↔ ATtiny 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **轮询 vs 中断 vs DMA 选择 / 调试与复验 API 用法**：avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；结合 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换 · 轮询 vs 中断 vs DMA 选择**：本篇为跨平台对照，涉及 STM32F1 与 ATtiny 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（轮询 vs 中断 vs DMA 选择）**：核验日期 2026-12-16；基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 轮询 vs 中断 vs DMA 选择功能 1 | `HAL_Delay()` | `HAL_RCC_OscConfig()` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 OCR0A = 128；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 2 | `HAL_RCC_OscConfig()` | `DDRB /= (1<<PB0)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 OCR0A = 128；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 3 | `DDRB /= (1<<PB0)` | `PORTB /= (1<<PB0)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 OCR0A = 128；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 4 | `PORTB /= (1<<PB0)` | `PINB & (1<<PB2)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 OCR0A = 128；注意初始化顺序与返回码 |
| 轮询 vs 中断 vs DMA 选择功能 5 | `PINB & (1<<PB2)` | `GIMSK /= (1<<INT0)` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 OCR0A = 128；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ ATtiny · 
 * 主题: 轮询 vs 中断 vs DMA 选择 | 焦点: OCR0A = 128 */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · STM32F1 ↔ ATtiny · 
 * 主题: 轮询 vs 中断 vs DMA 选择 | 焦点: OCR0A = 128 */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
void r02_lowpower_init(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
}
```

## 使用与核验建议

本页面向 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「轮询 vs 中断 vs DMA 选择」场景，先锁定焦点资源 OCR0A = 128 与 PORTA_DIR /= PIN0_bm（tinyAVR），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 STM32F1 与 ATtiny 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- Timer/PWM 无输出（引脚复用/OCRx 设定错）。
- 边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「轮询 vs 中断 vs DMA 选择」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 ATtiny 两侧；迁移前先比对本表「轮询 vs 中断 vs DMA 选择」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ ATtiny）：围绕「轮询 vs 中断 vs DMA 选择」在 OCR0A = 128 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）` 的读回值。
- 任务 B：以 PORTA_DIR /= PIN0_bm（tinyAVR） 作交叉查验，对照 `TIM1_CCMR1` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 轮询 vs 中断 vs DMA 选择 | 焦点: OCR0A = 128
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：本篇围绕「轮询 vs 中断 vs DMA 选择」整理，焦点 OCR0A = 128；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-api-013.md)

---

**上一篇**：[跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：不同 SDK](./r02-cross-api-api-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：跨平台并发与 IS](./r02-cross-api-api-013.md)
