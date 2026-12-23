---
title: "跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：不同 SDK 版本 API 差异（STM32F1 ↔ ATmega328P）"
description: "STM32F1 ↔ ATmega328P API 对照速查表：不同 SDK 版本 API 差异；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：不同 SDK 版本 API 差异（STM32F1 ↔ ATmega328P）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **不同 SDK 版本 API 差异 / API 体系与版本**：STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）运用 STM32CubeF1 v1.8.x；本篇版本手册。本篇聚焦「不同 SDK 版本 API 差异」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · 不同 SDK 版本 API 差异**：PORTB |= (1&lt;&lt;PB5)、PINB & (1&lt;&lt;PB0)、EICRA = (1&lt;&lt;ISC01)；配合 STM32F1：AFIO_EXTICR1–4；ATmega328P：EIFR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（不同 SDK 版本 API 差异）**：EIMSK |= (1&lt;&lt;INT0)、ISR(INT0_vect)；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；ATmega328P：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设置触发沿、EIMSK 使能；引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设置（任意 IO 可触发）；全局中断 sei/SREG.I；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **不同 SDK 版本 API 差异｜定时器与 PWM API**：PCICR |= (1&lt;&lt;PCIE2)、PCMSK2 |= (1&lt;&lt;PCINT20)；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；ATmega328P：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；另有看门狗定时器 WDT；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；ATmega328P：6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；Arduino analogWrite 8-bit 分辨率；Timer1 可设置 16-bit 自定义频率；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **不同 SDK 版本 API 差异 / 低功耗与唤醒 API**：TCCR1A = (1&lt;&lt;COM1A1)|(1&lt;&lt;WGM11)、TCCR1B = (1&lt;&lt;WGM12)|(1&lt;&lt;CS11)；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；ATmega328P：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；经由 SMCR（SM2:0 + SE）进入 sleep_cpu；Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · 不同 SDK 版本 API 差异**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（不同 SDK 版本 API 差异）**：STM32F1：HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）；ATmega328P：SRAM 不足/栈溢出（String 动态分配）；排查每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **不同 SDK 版本 API 差异｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同 SDK 版本 API 差异 / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F1 ↔ ATmega328P 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法 · 不同 SDK 版本 API 差异**：STM32CubeMX -q project.ioc；结合 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（不同 SDK 版本 API 差异）**：本篇为跨平台对照，涉及 STM32F1 与 ATmega328P 两侧；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 不同 SDK 版本 API 差异功能 1 | `PORTB /= (1<<PB5)` | `PINB & (1<<PB0)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 set_sleep_mode(SLEEP_MODE_PWR_DOWN)；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 2 | `PINB & (1<<PB0)` | `EICRA = (1<<ISC01)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 set_sleep_mode(SLEEP_MODE_PWR_DOWN)；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 3 | `EICRA = (1<<ISC01)` | `EIMSK /= (1<<INT0)` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 set_sleep_mode(SLEEP_MODE_PWR_DOWN)；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 4 | `EIMSK /= (1<<INT0)` | `ISR(INT0_vect)` | 本篇 SDK：STM32CubeF1 v1.8.x；焦点 set_sleep_mode(SLEEP_MODE_PWR_DOWN)；注意初始化顺序与返回码 |
| 不同 SDK 版本 API 差异功能 5 | `ISR(INT0_vect)` | `PCICR /= (1<<PCIE2)` | 本表 SDK：STM32CubeF1 v1.8.x；焦点 set_sleep_mode(SLEEP_MODE_PWR_DOWN)；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ ATmega328P · 
 * 主题: 不同 SDK 版本 API 差异 | 焦点: set_sleep_mode(SLEEP_MODE_PWR_DOWN) */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · STM32F1 ↔ ATmega328P · 
 * 主题: 不同 SDK 版本 API 差异 | 焦点: set_sleep_mode(SLEEP_MODE_PWR_DOWN) */
#include <avr/io.h>
#include <avr/interrupt.h>
ISR(INT0_vect) { PORTB ^= (1 << PB5); }
void r02_exti_init(void) {
    DDRB |= (1 << PB5);
    EICRA |= (1 << ISC01);
    EIMSK |= (1 << INT0);
    sei();
}
```

## 使用与核验建议

围绕 STM32F1 ↔ ATmega328P 的「不同 SDK 版本 API 差异」，先在实板或仿真中复验 set_sleep_mode(SLEEP_MODE_PWR_DOWN)，再对照 HAL_GPIO_Init 与下方表格完成设置复核。本篇为跨平台对照，涉及 STM32F1 与 ATmega328P 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PCINT 不触发（PCICR/PCMSKx 未设置）。
- analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配）。
- SRAM 不足/栈溢出（String 动态分配）。
- 复现边界：的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 ATmega328P 两侧；迁移前先查验本篇「不同 SDK 版本 API 差异」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「不同 SDK 版本 API 差异」在 set_sleep_mode(SLEEP_MODE_PWR_DOWN) 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 HAL_GPIO_Init 作交叉排查，对照 `TIMSK0` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 不同 SDK 版本 API 差异 | 焦点: set_sleep_mode(SLEEP_MODE_PWR_DOWN)
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：核验口径：STM32F1 ↔ ATmega328P 的 set_sleep_mode(SLEEP_MODE_PWR_DOWN) 与 HAL_GPIO_Init 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-api-012.md)

---

**上一篇**：[跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：错误处理/返回码 AP](./r02-cross-api-api-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F1 ↔ ATtiny API 对照速查表：轮询 vs 中断 v](./r02-cross-api-api-012.md)
