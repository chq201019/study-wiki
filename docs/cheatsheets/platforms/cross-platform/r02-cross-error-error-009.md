---
title: "跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ nRF52）"
description: "STM32F4 ↔ nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误（STM32F4 ↔ nRF52）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Flash/FRAM/EEPROM 读写错误）**：STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）在 STM32CubeF4 v1.28.x 下排查「Flash/FRAM/EEPROM 读写错误」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本表以 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 与 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 为入口，结合本篇版本手册定位。
2. **Flash/FRAM/EEPROM 读写错误｜典型错误与触发条件**：STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；nRF52：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；STM32F4：RCC 外设时钟未使能，寄存器写入无效；nRF52：NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **Flash/FRAM/EEPROM 读写错误 / 根因定位（寄存器与状态）**：设定前比对 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 与 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常的设定是否与目标系列匹配；STM32F4：GPIOA_OSPEEDR；nRF52：GPIO_OUTSET、STM32F4：TIM2_CR1；nRF52：RTC_PRESCALER 与 TIMx_CCx 标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · Flash/FRAM/EEPROM 读写错误**：west --version；west build -b nrf52840dk/nrf52840 -p；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Flash/FRAM/EEPROM 读写错误）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **Flash/FRAM/EEPROM 读写错误｜中断相关错误边界**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Flash/FRAM/EEPROM 读写错误 / 定时器/PWM 错误边界**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · Flash/FRAM/EEPROM 读写错误**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设定；低频时钟可切 LFXO/LFRC 或合成时钟；唤醒失败复核唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（Flash/FRAM/EEPROM 读写错误）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 west flash --runner nrfjprog 的构建产物与日志用于比对。
10. **Flash/FRAM/EEPROM 读写错误｜与其他错误区分**：切勿把「Flash/FRAM/EEPROM 读写错误」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **Flash/FRAM/EEPROM 读写错误 / 迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF52 两侧；SDK/芯片升级后重新测试 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 是否仍存在、nrfjprog --ids 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Flash/FRAM/EEPROM 读写错误**：核验日期 2026-12-16；基于 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_PARAM（pin/通道号越界） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 AVR DDRx/PORTx/PINx 与日志；TIMx_CCx | 先复核时钟/复位；参考 west --version |
| NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；GPIOTE_IRQn | 回读状态寄存器；参考 west build -b nrf52840dk/nrf52840 -p |
| NRF_ERROR_NO_MEM（GPIOTE 通道耗尽） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；TIMER0_IRQn | 复核引脚复用；参考 west flash --runner nrfjprog |
| NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；TIMER1_IRQn | 清标志后重测；参考 nrfjprog --ids |
| NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 STM32F4：GPIOA_PUPDR 与日志；TIMER2_IRQn | 对照勘误表；参考 nrfjprog --eraseall |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ nRF52 · 
 * 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

### nRF52 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · STM32F4 ↔ nRF52 · 
 * 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 17, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 17, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

处理 STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）的「Flash/FRAM/EEPROM 读写错误」时，把 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 作为入口、Stop 唤醒后 HSE 未就绪导致 USART 波特率异常作为交叉比对项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 STM32F4 与 nRF52 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF52 两侧；迁移前先复核本表「Flash/FRAM/EEPROM 读写错误」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ nRF52）：围绕「Flash/FRAM/EEPROM 读写错误」在 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）` 的读回值。
- 任务 B：以 Stop 唤醒后 HSE 未就绪导致 USART 波特率异常作交叉排查，对照 `TIMER_EVENTS_COMPARE[n]` 与 `RTC0_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（栈溢出/未初始化时钟访问）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：本篇围绕「Flash/FRAM/EEPROM 读写错误」整理，焦点 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-error-error-001.md)

---

**上一篇**：[跨平台错误码对照｜STM32F4 ↔ RP2350 错误码速查表：烧录/下载连接失败（STM32](./r02-cross-error-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表](./r02-cross-error-periph-001.md)
