---
title: "nRF52 错误码速查表：引脚复用/约束冲突（nRF52840 Dongle）"
description: "nRF52 错误码速查表：引脚复用/约束冲突；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/timer"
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

# nRF52 错误码速查表：引脚复用/约束冲突（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 引脚复用/约束冲突**：nRF52（nRF52840 Dongle）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「引脚复用/约束冲突」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 与 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 为入口，结合本页版本手册定位。
2. **典型错误与触发条件（引脚复用/约束冲突）**：低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）；NRF_ERROR_INVALID_PARAM（pin/通道号越界）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **引脚复用/约束冲突｜根因定位（寄存器与状态）**：记录与复现时保留 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 的设置是否与目标系列匹配；GPIO_OUTSET、TIMER_MODE 与 GPIOTE_IRQn 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **引脚复用/约束冲突 / 定位命令与日志**：west build -t menuconfig；west --version；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 引脚复用/约束冲突**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（引脚复用/约束冲突）**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **引脚复用/约束冲突｜定时器/PWM 错误边界**：Watchdog（WDT）；无独立硬 PWM 外设（nRF52 无 PWM 控制器）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **引脚复用/约束冲突 / 低功耗/看门狗/复位错误边界**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；唤醒失败查验唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发复核清单 · 引脚复用/约束冲突**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 west build -b nrf52840dk/nrf52840 -p 的构建产物与日志用于比对。
10. **与其他错误区分（引脚复用/约束冲突）**：勿把「引脚复用/约束冲突」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **引脚复用/约束冲突｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 NRF_ERROR_INVALID_PARAM（pin/通道号越界） 是否仍存在、west flash --runner nrfjprog 工具参数是否变化，并对比修改前后寄存器读值。
12. **引脚复用/约束冲突 / 来源与核验边界**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） | 引脚复用/约束冲突相关现象/触发条件 | 查 GPIO_OUTSET 与日志；GPIOTE_IRQn | 先复核时钟/复位；参考 west build -t menuconfig |
| NRF_ERROR_INVALID_PARAM（pin/通道号越界） | 引脚复用/约束冲突相关现象/触发条件 | 查 GPIO_OUTCLR 与日志；TIMER0_IRQn | 回读状态寄存器；参考 west --version |
| NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | 引脚复用/约束冲突相关现象/触发条件 | 查 GPIO_IN 与日志；TIMER1_IRQn | 复核引脚复用；参考 west build -b nrf52840dk/nrf52840 -p |
| NRF_ERROR_NO_MEM（GPIOTE 通道耗尽） | 引脚复用/约束冲突相关现象/触发条件 | 查 GPIO_DETECT 与日志；TIMER2_IRQn | 清标志后重测；参考 west flash --runner nrfjprog |
| NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） | 引脚复用/约束冲突相关现象/触发条件 | 查 GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 与日志；RTC0_IRQn | 对照勘误表；参考 nrfjprog --ids |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52840 Dongle · 
 * 主题: 引脚复用/约束冲突 | 焦点: NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1600, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本页后可直接按 nRF52840 Dongle 的「引脚复用/约束冲突」查验清单查验 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- 设置边界：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「引脚复用/约束冲突」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「引脚复用/约束冲突」在 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `GPIO_OUT` 的读回值。
- 任务 B：以 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 作交叉比对，对照 `RTC_EVENTS_COMPARE[n]` 与 `RTC1_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「APP_ERROR_CHECK 触发断言/死循环」边界场景，按本页定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 引脚复用/约束冲突 | 焦点: NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的 NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） 与 NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-error-015.md)

---

**上一篇**：[nRF52 错误码速查表：版本/芯片/板级不匹配（nRF52840-DK）](./r02-nrf52-error-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 错误码速查表：启动/BOOT/复位异常（nRF52832-DK）](./r02-nrf52-error-015.md)
