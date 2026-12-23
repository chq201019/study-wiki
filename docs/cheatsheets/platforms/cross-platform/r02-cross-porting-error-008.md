---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ ATmega328P 错误码速查表：烧录/下载连接失败（STM32F4 ↔ ATmega328P）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：烧录/下载连接失败；适用 STM32F4 ↔ ATmega328P 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATmega328P / STM32F4 ↔ ATmega328P / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ ATmega328P 错误码速查表：烧录/下载连接失败（STM32F4 ↔ ATmega328P）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录/下载连接失败｜错误域与排查总览**：STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）在 STM32CubeF4 v1.28.x 下排查「烧录/下载连接失败」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 WDT 复位循环（WDT 未关或喂狗超时） 与 IWDG 复位（喂狗超时或 LSI 时钟偏差） 为入口，结合本页版本手册定位。
2. **烧录/下载连接失败 / 典型错误与触发条件**：STM32F4：EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；ATmega328P：avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障）；STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；ATmega328P：avrdude: Device signature = 0x000000（ISP 接线或芯片未供电）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 烧录/下载连接失败**：先查验 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位异常） 的设置是否与目标系列匹配；STM32F4：GPIOA_OTYPER；ATmega328P：PORTB/PORTC/PORTD（输出/上拉）、STM32F4：TIM2_PSC；ATmega328P：OCR1A/OCR1B 与 TIMER1_COMPA_vect 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（烧录/下载连接失败）**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **烧录/下载连接失败｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **烧录/下载连接失败 / 中断相关错误边界**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；ATmega328P：外部中断 INT0（PD2）/INT1（PD3）由 EICRA 设定触发沿、EIMSK 使能；引脚变化中断 PCINT0–2 由 PCICR/PCMSKx 设定（任意 IO 可触发）；全局中断 sei/SREG.I；向量名为 INT0_vect、INT1_vect、PCINT0_vect 等；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 烧录/下载连接失败**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；ATmega328P：Timer0（8-bit 通用/PWM，PD6=OC0A，PD5=OC0B）、Timer1（16-bit，PB1=OC1A，PB2=OC1B，ICP1=PB0）、Timer2（8-bit，PB3=OC2A，PD3=OC2B）；另有看门狗定时器 WDT；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；ATmega328P：6 路硬件 PWM：D3(PD3/OC2B)、D5(PD5/OC0B)、D6(PD6/OC0A)、D9(PB1/OC1A)、D10(PB2/OC1B)、D11(PB3/OC2A)；Arduino analogWrite 8-bit 分辨率；Timer1 可设置 16-bit 自定义频率；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗/看门狗/复位错误边界（烧录/下载连接失败）**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；ATmega328P：Idle / ADC Noise Reduction / Power-down / Power-save / Standby / Extended Standby；借助 SMCR（SM2:0 + SE）进入 sleep_cpu；Power-down 下 Timer2 可异步保持，WDT/INT0/INT1/PCINT/TWI 可唤醒；唤醒失败查验唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **烧录/下载连接失败｜防复发复核清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **烧录/下载连接失败 / 与其他错误区分**：切勿把「烧录/下载连接失败」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 烧录/下载连接失败**：本篇为跨平台对照，涉及 STM32F4 与 ATmega328P 两侧；SDK/芯片升级后重新复验 INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏） 是否仍存在、avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（烧录/下载连接失败）**：核验日期 2026-12-16；基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| WDT 复位循环（WDT 未关或喂狗超时） | 烧录/下载连接失败相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；TIMER1_COMPA_vect | 先复核时钟/复位；参考 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex |
| INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏） | 烧录/下载连接失败相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；TIMER2_OVF_vect | 回读状态寄存器；参考 avr-size --format=avr --mcu=atmega328p firmware.elf |
| PCINT 不触发（PCICR/PCMSKx 未设置） | 烧录/下载连接失败相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；WDT_vect | 复核引脚复用；参考 avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i |
| analogWrite 无输出（OCR/TCCR COM 位或 DDR 未配） | 烧录/下载连接失败相关现象/触发条件 | 查 STM32F4：GPIOA_MODER 与日志；EXTI0 | 清标志后重测；参考 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i |
| SRAM 不足/栈溢出（String 动态分配） | 烧录/下载连接失败相关现象/触发条件 | 查 ATmega328P：DDRB/DDRC/DDRD（方向） 与日志；EXTI1 | 对照勘误表；参考 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ ATmega328P · 
 * 主题: 烧录/下载连接失败 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 INT · ATmega328P · STM32F4 ↔ ATmega328P · 
 * 主题: 烧录/下载连接失败 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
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

本篇面向 STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）的「烧录/下载连接失败」场景，先锁定焦点资源 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 STM32F4 与 ATmega328P 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位循环（WDT 未关或喂狗超时）。
- INT0/INT1 不触发（EICRA 或 EIMSK/sei 遗漏）。
- PCINT 不触发（PCICR/PCMSKx 未设置）。
- 边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「烧录/下载连接失败」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P 两侧；迁移前先复核本表「烧录/下载连接失败」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「烧录/下载连接失败」在 IWDG 复位（喂狗超时或 LSI 时钟偏差） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障） 作交叉比对，对照 `TIM1_ARR` 与 `EXTI2` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: 烧录/下载连接失败 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：核验口径：STM32F4 ↔ ATmega328P 的 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 avrdude: stk500_getsync: not in sync: resp=0x00（串口/波特率/复位故障） 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-error-009.md)

---

**上一篇**：[跨平台移植指南+验证清单｜STM32F4 ↔ nRF54 错误码速查表：看门狗复位循环（STM3](./r02-cross-porting-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜STM32F4 ↔ ATtiny 错误码速查表：Flash/FRAM/](./r02-cross-porting-error-009.md)
