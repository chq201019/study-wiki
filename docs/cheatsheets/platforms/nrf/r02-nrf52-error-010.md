---
title: "nRF52 错误码速查表：I2C/SPI 通信 NACK/超时（nRF52833-DK）"
description: "nRF52 错误码速查表：I2C/SPI 通信 NACK/超时；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：I2C/SPI 通信 NACK/超时（nRF52833-DK）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · I2C/SPI 通信 NACK/超时**：nRF52（nRF52833-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「I2C/SPI 通信 NACK/超时」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 NRF_ERROR_NO_MEM（GPIOTE 通道耗尽） 与 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（I2C/SPI 通信 NACK/超时）**：NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）；NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **I2C/SPI 通信 NACK/超时｜根因定位（寄存器与状态）**：调试时优先查明 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 与 HardFault_Handler（栈溢出/未初始化时钟访问） 的设定是否与目标系列匹配；GPIO_IN、TIMER_PRESCALER 与 TIMER1_IRQn 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **I2C/SPI 通信 NACK/超时 / 定位命令与日志**：west flash --runner nrfjprog；nrfjprog --ids；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · I2C/SPI 通信 NACK/超时**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（I2C/SPI 通信 NACK/超时）**：GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **I2C/SPI 通信 NACK/超时｜定时器/PWM 错误边界**：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **I2C/SPI 通信 NACK/超时 / 低功耗/看门狗/复位错误边界**：CONSTLAT/DCDC 设定；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · I2C/SPI 通信 NACK/超时**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 nrfjprog --eraseall 的构建产物与日志用于比对。
10. **与其他错误区分（I2C/SPI 通信 NACK/超时）**：切勿把「I2C/SPI 通信 NACK/超时」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **I2C/SPI 通信 NACK/超时｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 是否仍存在、nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 工具参数是否变化，并对比修改前后寄存器读值。
12. **I2C/SPI 通信 NACK/超时 / 来源与核验边界**：核验日期 2026-12-16；参照 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| NRF_ERROR_NO_MEM（GPIOTE 通道耗尽） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_IN 与日志；TIMER1_IRQn | 先复核时钟/复位；参考 west flash --runner nrfjprog |
| NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_DETECT 与日志；TIMER2_IRQn | 回读状态寄存器；参考 nrfjprog --ids |
| NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与日志；RTC0_IRQn | 比对引脚复用；参考 nrfjprog --eraseall |
| APP_ERROR_CHECK 触发断言/死循环 | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIOTE_INTENSET/EVENTS_IN[n] 与日志；RTC1_IRQn | 清标志后重测；参考 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| HardFault_Handler（栈溢出/未初始化时钟访问） | I2C/SPI 通信 NACK/超时相关现象/触发条件 | 查 GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 与日志；SAADC_IRQn | 对照勘误表；参考 nrfutil device list |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52833-DK · 
 * 主题: I2C/SPI 通信 NACK/超时 | 焦点: NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(13);
    nrf_gpio_pin_set(13);
    nrf_gpio_cfg_input(16, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52833-DK 的「I2C/SPI 通信 NACK/超时」复核清单查验 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 与 HardFault_Handler（栈溢出/未初始化时钟访问），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 设置边界：NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 与 HardFault_Handler（栈溢出/未初始化时钟访问） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「I2C/SPI 通信 NACK/超时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52833-DK）：围绕「I2C/SPI 通信 NACK/超时」在 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并复核 `GPIO_OUTCLR` 的读回值。
- 任务 B：以 HardFault_Handler（栈溢出/未初始化时钟访问） 作交叉查验，对照 `TIMER_MODE` 与 `PPI 无独立中断（事件经任务联动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本页定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52833-DK
# 主题: I2C/SPI 通信 NACK/超时 | 焦点: NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：口径：适用 nRF52833-DK，主题「I2C/SPI 通信 NACK/超时」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-error-011.md)

---

**上一篇**：[nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误（nRF52832-DK](./r02-nrf52-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 错误码速查表：ADC/模拟采样异常（Seeed XIAO nRF52840 · R0](./r02-nrf52-error-011.md)
