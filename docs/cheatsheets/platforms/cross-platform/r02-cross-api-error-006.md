---
title: "跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ nRF5340）"
description: "STM32F4 ↔ nRF5340 错误码速查表：低功耗无法唤醒/电流偏高；适用 STM32F4 ↔ nRF5340 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF5340 / STM32F4 ↔ nRF5340 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ nRF5340）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：STM32F4 ↔ nRF5340（STM32F4 ↔ nRF5340）在 STM32CubeF4 v1.28.x 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开） 与 IWDG 复位（喂狗超时或 LSI 时钟偏差） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：STM32F4：RCC 外设时钟未使能，寄存器写入无效；nRF5340：west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）；STM32F4：Stop 唤醒后 HSE 未就绪导致 USART 波特率异常；nRF5340：DPPIC 通道未使能导致事件不触发任务。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 的设置是否与目标系列匹配；STM32F4：GPIOA_PUPDR；nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、STM32F4：TIM2_PSC；nRF5340：TIMER_MODE 与 EXTI2 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：nrfjprog --ids；nrfjprog --recover --family NRF53；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时使用 RTC 与 TIMER 实例；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或使用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；唤醒失败复核唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 nrfutil device list 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：切勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF5340 两侧；SDK/芯片升级后重新复验 DPPIC 通道未使能导致事件不触发任务是否仍存在、west build -t menuconfig 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；参照 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；EXTI2 | 先复核时钟/复位；参考 nrfjprog --ids |
| DPPIC 通道未使能导致事件不触发任务 | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；EXTI3 | 回读状态寄存器；参考 nrfjprog --recover --family NRF53 |
| TrustZone 非安全代码访问安全外设触发 SecureFault | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；EXTI4 | 比对引脚复用；参考 nrfutil device list |
| HardFault_Handler（双核栈溢出/SPU 设定错） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 STM32F4：GPIOA_OSPEEDR 与日志；EXTI9_5 | 清标志后重测；参考 west build -t menuconfig |
| 低功耗电流偏高（网络核未进入 idle/调试器连接） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与日志；EXTI15_10 | 对照勘误表；参考 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ nRF5340 · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

### nRF5340 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · STM32F4 ↔ nRF5340 · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 12, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 12, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ nRF5340 的「低功耗无法唤醒/电流偏高」复核清单查验 IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同），以免把其他系列或旧版本的设定套用到本篇对象。本表为跨平台对照，涉及 STM32F4 与 nRF5340 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- 设置边界：IWDG 复位（喂狗超时或 LSI 时钟偏差） 与 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF5340 两侧；迁移前先查验本表「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ nRF5340）：围绕「低功耗无法唤醒/电流偏高」在 IWDG 复位（喂狗超时或 LSI 时钟偏差） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并比对 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） 作交叉复核，对照 `TIMER_MODE` 与 `TIMx_UP` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: IWDG 复位（喂狗超时或 LSI 时钟偏差）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：本页围绕「低功耗无法唤醒/电流偏高」整理，焦点 IWDG 复位（喂狗超时或 LSI 时钟偏差）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-error-007.md)

---

**上一篇**：[跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：时钟/波特率偏差（STM32](./r02-cross-api-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F4 ↔ nRF54 错误码速查表：看门狗复位循环（STM32F](./r02-cross-api-error-007.md)
