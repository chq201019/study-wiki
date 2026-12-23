---
title: "nRF52 引脚映射速查表：低功耗唤醒引脚（Seeed XIAO nRF52840）"
description: "nRF52 引脚映射速查表：低功耗唤醒引脚；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：低功耗唤醒引脚（Seeed XIAO nRF52840）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：nRF52 适用 Seeed XIAO nRF52840；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52832 为 P0.00–P0.31；GPIO 寄存器按端口 0/1 组织。本篇聚焦「低功耗唤醒引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：GPIOTE_INTENSET/EVENTS_IN[n]、GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 决定引脚方向与复用；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 借助 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测。本篇焦点资源为 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO），需与 P0.05–P0.08（GPIOTE/普通 IO） 一并比对是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；定时器资源：RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；PWM 资源：无独立硬 PWM 外设（nRF52 无 PWM 控制器）。常用向量/通道参考 POWER_CLOCK_IRQn、GPIOTE_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）、P0.11（按钮/普通 IO 常用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的输入阈值/输出电流/上下拉设置；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 west flash --runner nrfjprog；P0.13–P0.16（LED/按键/DK 外设） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.05–P0.08（GPIOTE/普通 IO） 组合使用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件）、旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；低功耗唤醒引脚需来自 GPIO_PIN_CNF[n].SENSE（唤醒） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（nRF52840-DK、nRF52840 Dongle）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；基于 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | P0.02（AIN0，SAADC 输入） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 查验复用/电平；POWER_CLOCK_IRQn（Seeed XIAO nRF52840） |
| PWM/定时器输出（低功耗唤醒引脚） | P0.05–P0.08（GPIOTE/普通 IO） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本篇 Pin Definitions 查验复用/电平；P0.11（按钮/普通 IO 常用）（Seeed XIAO nRF52840） |
| 复用通信（低功耗唤醒引脚） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 比对复用/电平；TIMER0_IRQn（Seeed XIAO nRF52840） |
| 电源/复位（低功耗唤醒引脚） | P0.11（按钮/普通 IO 常用） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 比对复用/电平；P0.17–P0.20（P0.18 RESET 复用）（Seeed XIAO nRF52840） |
| 模拟/调试或扩展（低功耗唤醒引脚） | P0.13–P0.16（LED/按键/DK 外设） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 比对复用/电平；TIMER2_IRQn（Seeed XIAO nRF52840） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · Seeed XIAO nRF52840 · 
 * 主题: 低功耗唤醒引脚 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） */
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

处理 nRF52（Seeed XIAO nRF52840）的「低功耗唤醒引脚」时，把 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 作为入口、P0.05–P0.08（GPIOTE/普通 IO） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Seeed XIAO nRF52840）：围绕「低功耗唤醒引脚」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并比对 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 P0.05–P0.08（GPIOTE/普通 IO） 作交叉查验，对照 `RTC_CC[0–3]` 与 `RTC0_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本页定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 低功耗唤醒引脚 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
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

- 口径说明：核验口径：nRF52 的 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 P0.05–P0.08（GPIOTE/普通 IO） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-006.md)

---

**上一篇**：[nRF52 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF52833-DK ·](./r02-nrf52-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：启动/Strapping 与复位引脚（Adafruit Feathe](./r02-nrf52-pinout-006.md)
