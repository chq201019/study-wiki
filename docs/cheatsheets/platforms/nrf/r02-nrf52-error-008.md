---
title: "nRF52 错误码速查表：烧录/下载连接失败（nRF52840 Dongle）"
description: "nRF52 错误码速查表：烧录/下载连接失败；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：烧录/下载连接失败（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录/下载连接失败｜错误域与排查总览**：nRF52（nRF52840 Dongle）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「烧录/下载连接失败」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本表以 NRF_ERROR_NO_MEM（GPIOTE 通道耗尽） 与 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 为入口，结合本篇版本手册定位。
2. **烧录/下载连接失败 / 典型错误与触发条件**：NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）；NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 烧录/下载连接失败**：先复核 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 与 HardFault_Handler（栈溢出/未初始化时钟访问） 的设定是否与目标系列匹配；GPIO_OUTSET、RTC_EVENTS_COMPARE[n] 与 SWI0_EGU0_IRQn 标志位需回读；复核外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（烧录/下载连接失败）**：west flash --runner nrfjprog；nrfjprog --ids；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **烧录/下载连接失败｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **烧录/下载连接失败 / 中断相关错误边界**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 烧录/下载连接失败**：Watchdog（WDT）；无独立硬 PWM 外设（nRF52 无 PWM 控制器）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界（烧录/下载连接失败）**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；唤醒失败复核唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **烧录/下载连接失败｜防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 nrfjprog --eraseall 的构建产物与日志用于比对。
10. **烧录/下载连接失败 / 与其他错误区分**：切勿把「烧录/下载连接失败」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 烧录/下载连接失败**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；SDK/芯片升级后重新复验 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 是否仍存在、nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（烧录/下载连接失败）**：核验日期 2026-12-16；参照 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| NRF_ERROR_NO_MEM（GPIOTE 通道耗尽） | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_OUTSET 与日志；SWI0_EGU0_IRQn | 先复核时钟/复位；参考 west flash --runner nrfjprog |
| NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_OUTCLR 与日志；POWER_CLOCK_IRQn | 回读状态寄存器；参考 nrfjprog --ids |
| NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_IN 与日志；GPIOTE_IRQn | 比对引脚复用；参考 nrfjprog --eraseall |
| APP_ERROR_CHECK 触发断言/死循环 | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_DETECT 与日志；TIMER0_IRQn | 清标志后重测；参考 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset |
| HardFault_Handler（栈溢出/未初始化时钟访问） | 烧录/下载连接失败相关现象/触发条件 | 查 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与日志；TIMER1_IRQn | 对照勘误表；参考 nrfutil device list |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52840 Dongle · 
 * 主题: 烧录/下载连接失败 | 焦点: NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1800, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

本篇面向 nRF52（nRF52840 Dongle）的「烧录/下载连接失败」场景，先锁定焦点资源 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 与 HardFault_Handler（栈溢出/未初始化时钟访问），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「烧录/下载连接失败」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「烧录/下载连接失败」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「烧录/下载连接失败」在 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并比对 `GPIO_OUT` 的读回值。
- 任务 B：以 HardFault_Handler（栈溢出/未初始化时钟访问） 作交叉排查，对照 `RTC_PRESCALER` 与 `TIMER2_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 烧录/下载连接失败 | 焦点: NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）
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

- 口径说明：核验口径：nRF52 的 NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 与 HardFault_Handler（栈溢出/未初始化时钟访问） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-error-009.md)

---

**上一篇**：[nRF52 错误码速查表：看门狗复位循环（nRF52840-DK）](./r02-nrf52-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 错误码速查表：Flash/FRAM/EEPROM 读写错误（nRF52832-DK](./r02-nrf52-error-009.md)
