---
title: "nRF52 引脚映射速查表：跨封装引脚兼容性（nRF52840 Dongle）"
description: "nRF52 引脚映射速查表：跨封装引脚兼容性；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：跨封装引脚兼容性（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨封装引脚兼容性｜适用封装与引脚总览**：nRF52 适用 nRF52840 Dongle；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；P0.00–P0.31 + P1.00–P1.15（nRF52840，共 48 GPIO；P0.18 可作 RESET 设定）；nRF52832 为 P0.00–P0.31。本篇聚焦「跨封装引脚兼容性」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **跨封装引脚兼容性 / 复用与方向设置机制**：GPIO_IN、GPIO_DETECT 决定引脚方向与复用；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置；P1 端口仅在 nRF52840/52833 等型号存在。本表焦点资源为 SWDIO/SWCLK（调试，固定引脚），需与 DEC1–DEC6 去耦电容引脚（按参考设计） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 跨封装引脚兼容性**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；定时器资源：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；PWM 资源：频率/分辨率受 TIMER 与 GPIOTE 通道限制。常用向量/通道参考 TIMER1_IRQn、TIMER2_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（跨封装引脚兼容性）**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、P0.02（AIN0，SAADC 输入）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「跨封装引脚兼容性」的首要排查项。
5. **跨封装引脚兼容性｜GPIO 电气与驱动能力**：写代码前先锁定 SWDIO/SWCLK（调试，固定引脚） 的输入阈值/输出电流/上下拉设置；nRF52 的 GPIO 经由 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **跨封装引脚兼容性 / 调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；P0.05–P0.08（GPIOTE/普通 IO） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **焦点引脚/资源细查 · 跨封装引脚兼容性**：SWDIO/SWCLK（调试，固定引脚） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 DEC1–DEC6 去耦电容引脚（按参考设计） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（跨封装引脚兼容性）**：无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）、I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **跨封装引脚兼容性｜低功耗与定时引脚约束**：低频时钟可切 LFXO/LFRC 或合成时钟；低功耗唤醒引脚需来自 CLOCK_LFCLKSRC/LFCLKSTAT 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **跨封装引脚兼容性 / 封装/板卡/版本差异**：同系列不同封装或板卡（Adafruit Feather nRF52840、nRF52840-DK）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · 跨封装引脚兼容性**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（跨封装引脚兼容性）**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（跨封装引脚兼容性） | VDD/VDDH/NFC 电源与去耦 | 焦点 SWDIO/SWCLK（调试，固定引脚） | 按本篇 Pin Definitions 查验复用/电平；TIMER1_IRQn（nRF52840 Dongle） |
| PWM/定时器输出（跨封装引脚兼容性） | DEC1–DEC6 去耦电容引脚（按参考设计） | 焦点 SWDIO/SWCLK（调试，固定引脚） | 按本篇 Pin Definitions 复核复用/电平；P0.02（AIN0，SAADC 输入）（nRF52840 Dongle） |
| 复用通信（跨封装引脚兼容性） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 焦点 SWDIO/SWCLK（调试，固定引脚） | 按本表 Pin Definitions 查验复用/电平；RTC0_IRQn（nRF52840 Dongle） |
| 电源/复位（跨封装引脚兼容性） | P0.02（AIN0，SAADC 输入） | 焦点 SWDIO/SWCLK（调试，固定引脚） | 按本表 Pin Definitions 复核复用/电平；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）（nRF52840 Dongle） |
| 模拟/调试或扩展（跨封装引脚兼容性） | P0.05–P0.08（GPIOTE/普通 IO） | 焦点 SWDIO/SWCLK（调试，固定引脚） | 按本篇 Pin Definitions 比对复用/电平；SAADC_IRQn（nRF52840 Dongle） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52840 Dongle · 
 * 主题: 跨封装引脚兼容性 | 焦点: SWDIO/SWCLK（调试，固定引脚） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1400, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

本篇面向 nRF52（nRF52840 Dongle）的「跨封装引脚兼容性」场景，先锁定焦点资源 SWDIO/SWCLK（调试，固定引脚） 与 DEC1–DEC6 去耦电容引脚（按参考设计），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「跨封装引脚兼容性」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「跨封装引脚兼容性」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「跨封装引脚兼容性」在 SWDIO/SWCLK（调试，固定引脚） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并比对 `GPIO_OUTCLR` 的读回值。
- 任务 B：以 DEC1–DEC6 去耦电容引脚（按参考设计） 作交叉排查，对照 `TIMER_MODE` 与 `PPI 无独立中断（事件经任务联动）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 跨封装引脚兼容性 | 焦点: SWDIO/SWCLK（调试，固定引脚）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的 SWDIO/SWCLK（调试，固定引脚） 与 DEC1–DEC6 去耦电容引脚（按参考设计） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-021.md)

---

**上一篇**：[nRF52 引脚映射速查表：GPIO 驱动能力与电流预算（nRF52840-DK](./r02-nrf52-pinout-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：GPIO 输入输出与上下拉（nRF52832-DK](./r02-nrf52-pinout-021.md)
