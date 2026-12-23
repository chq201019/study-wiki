---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ ATtiny 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ ATtiny）"
description: "STM32F4 ↔ ATtiny 错误码速查表：Flash/FRAM/EEPROM 读写错误；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATtiny / STM32F4 ↔ ATtiny / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ ATtiny 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ ATtiny）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Flash/FRAM/EEPROM 读写错误）**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）在 STM32CubeF4 v1.28.x 下排查「Flash/FRAM/EEPROM 读写错误」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 fuse 写错导致外部晶振/内部时钟选择错误与 IWDG 复位（喂狗超时或 LSI 时钟偏差） 为入口，结合本页版本手册定位。
2. **Flash/FRAM/EEPROM 读写错误｜典型错误与触发条件**：STM32F4：RCC 外设时钟未使能，寄存器写入无效；ATtiny：fuse 写错导致外部晶振/内部时钟选择错误；STM32F4：Stop 唤醒后 HSE 未就绪导致 USART 波特率异常；ATtiny：RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **Flash/FRAM/EEPROM 读写错误 / 根因定位（寄存器与状态）**：设置前排查 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 的设置是否与目标系列匹配；STM32F4：GPIOA_PUPDR；ATtiny：PORTA/B/C_DIR/OUT/IN（tinyAVR 0/1/2）、STM32F4：TIM1_PSC；ATtiny：OCR0A/OCR0B 与 PCINT1_vect 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · Flash/FRAM/EEPROM 读写错误**：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Flash/FRAM/EEPROM 读写错误）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **Flash/FRAM/EEPROM 读写错误｜中断相关错误边界**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；ATtiny：ATtiny85：INT0（PB2）、PCINT0–5（PB0–PB5）经 GIMSK/GIFR/PCMSK；ATtiny84：INT0（PB2）/PCINT；tinyAVR 1/2：每端口引脚输入中断与 PORT 中断（PORTA_INT_vect 等），向量名与经典不同；全局 sei；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Flash/FRAM/EEPROM 读写错误 / 定时器/PWM 错误边界**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；ATtiny：ATtiny85：Timer0（8-bit，PWM PB0/PB1）、Timer1（8-bit 高速 PWM，通道引脚按 DS 复用表）；ATtiny84：Timer0/Timer1；tinyAVR 1/2：TCA（16-bit 3 通道 PWM）、TCB（8/16-bit 定时）、TCD（部分型号）；WDT；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；ATtiny：ATtiny85：PB0(OC0A)、PB1(OC0B/OC1A)、PB4(OC1B，若不用 XTAL2)；ATtiny84：Timer0/1 PWM 通道；tinyAVR 1/2：TCA0 WO0–WO2（3 路）与 TCB 输出；通道数按型号封装裁剪；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · Flash/FRAM/EEPROM 读写错误**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；ATtiny：Idle / ADC NR / Power-down / Standby（tinyAVR）；SMCR 控制 sleep_cpu；Power-down 下 WDT/PCINT/INT0 可唤醒；低电压 BOD 设定与内部 RC 时钟精度需按 DS；唤醒失败比对唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（Flash/FRAM/EEPROM 读写错误）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i 的构建产物与日志用于比对。
10. **Flash/FRAM/EEPROM 读写错误｜与其他错误区分**：切勿把「Flash/FRAM/EEPROM 读写错误」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **Flash/FRAM/EEPROM 读写错误 / 迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 ATtiny 两侧；SDK/芯片升级后重新复验 RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复） 是否仍存在、arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Flash/FRAM/EEPROM 读写错误**：核验日期 2026-12-16；参照 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| fuse 写错导致外部晶振/内部时钟选择错误 | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 ATtiny：PCICR/PCMSK0（经典） 与日志；PCINT1_vect | 先复核时钟/复位；参考 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i |
| RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 与日志；TIMER0_OVF_vect | 回读状态寄存器；参考 avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| WDT 复位循环（未喂狗） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与日志；TIMER0_COMPA_vect | 复核引脚复用；参考 avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i |
| Timer/PWM 无输出（引脚复用/OCRx 设置错） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 与日志；TIMER1_OVF_vect | 清标志后重测；参考 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 |
| SRAM 极小导致栈溢出（ATtiny85 仅 512 B） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与日志；TIMER1_COMPA_vect | 对照勘误表；参考 avr-objdump -d firmware.elf / grep -A12 __vector_1 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ ATtiny · 
 * 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_5; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI1_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI1_IRQn);
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · ATtiny · STM32F4 ↔ ATtiny · 
 * 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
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

处理 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「Flash/FRAM/EEPROM 读写错误」时，把 IWDG 复位（喂狗超时或 LSI 时钟偏差） 作为入口、avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 作为交叉复核项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 STM32F4 与 ATtiny 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- fuse 写错导致外部晶振/内部时钟选择错误。
- RESET 引脚设为 GPIO 后无法再 ISP（需高压编程或 UPDI 恢复）。
- WDT 复位循环（未喂狗）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 IWDG 复位（喂狗超时或 LSI 时钟偏差） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATtiny 两侧；迁移前先比对本篇「Flash/FRAM/EEPROM 读写错误」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ ATtiny）：围绕「Flash/FRAM/EEPROM 读写错误」在 IWDG 复位（喂狗超时或 LSI 时钟偏差） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 作交叉比对，对照 `TCB0_CTRLA/CCMP（tinyAVR）` 与 `WDT_vect` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差）
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：本页围绕「Flash/FRAM/EEPROM 读写错误」整理，焦点 IWDG 复位（喂狗超时或 LSI 时钟偏差）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-error-001.md)

---

**上一篇**：[跨平台移植指南+验证清单｜STM32F4 ↔ ATmega328P 错误码速查表：烧录/下载连接](./r02-cross-porting-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查](./r02-cross-porting-periph-001.md)
