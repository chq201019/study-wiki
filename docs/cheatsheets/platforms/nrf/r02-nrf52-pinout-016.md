---
title: "nRF52 引脚映射速查表：看门狗与低功耗定时引脚（nRF52833-DK）"
description: "nRF52 引脚映射速查表：看门狗与低功耗定时引脚；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：看门狗与低功耗定时引脚（nRF52833-DK）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗与低功耗定时引脚｜适用封装与引脚总览**：nRF52 适用 nRF52833-DK；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；P0.00–P0.31 + P1.00–P1.15（nRF52840，共 48 GPIO；P0.18 可作 RESET 设定）；nRF52832 为 P0.00–P0.31。本表聚焦「看门狗与低功耗定时引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **看门狗与低功耗定时引脚 / 复用与方向设置机制**：GPIOTE_INTENSET/EVENTS_IN[n]、GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等） 决定引脚方向与复用；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置。本篇焦点资源为 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO），需与 P0.05–P0.08（GPIOTE/普通 IO） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 看门狗与低功耗定时引脚**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；定时器资源：APP_TIMER/软件定时器基于 RTC；PWM 资源：频率/分辨率受 TIMER 与 GPIOTE 通道限制。常用向量/通道参考 RTC1_IRQn、SAADC_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（看门狗与低功耗定时引脚）**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）、P0.11（按钮/普通 IO 常用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「看门狗与低功耗定时引脚」的首要排查项。
5. **看门狗与低功耗定时引脚｜GPIO 电气与驱动能力**：先查验 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的输入阈值/输出电流/上下拉设置；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 借助 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **看门狗与低功耗定时引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 nrfutil device list；P0.13–P0.16（LED/按键/DK 外设） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设置。
7. **焦点引脚/资源细查 · 看门狗与低功耗定时引脚**：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.05–P0.08（GPIOTE/普通 IO） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（看门狗与低功耗定时引脚）**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **看门狗与低功耗定时引脚｜低功耗与定时引脚约束**：低频时钟可切 LFXO/LFRC 或合成时钟；低功耗唤醒引脚需来自 CLOCK_HFCLKSTAT 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **看门狗与低功耗定时引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（Seeed XIAO nRF52840、Adafruit Feather nRF52840）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · 看门狗与低功耗定时引脚**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（看门狗与低功耗定时引脚）**：核验日期 2026-12-16；基于 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（看门狗与低功耗定时引脚） | P0.02（AIN0，SAADC 输入） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本篇 Pin Definitions 比对复用/电平；RTC1_IRQn（nRF52833-DK） |
| PWM/定时器输出（看门狗与低功耗定时引脚） | P0.05–P0.08（GPIOTE/普通 IO） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 复核复用/电平；P0.11（按钮/普通 IO 常用）（nRF52833-DK） |
| 复用通信（看门狗与低功耗定时引脚） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 复核复用/电平；PPI 无独立中断（事件经任务联动）（nRF52833-DK） |
| 电源/复位（看门狗与低功耗定时引脚） | P0.11（按钮/普通 IO 常用） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本篇 Pin Definitions 查验复用/电平；P0.17–P0.20（P0.18 RESET 复用）（nRF52833-DK） |
| 模拟/调试或扩展（看门狗与低功耗定时引脚） | P0.13–P0.16（LED/按键/DK 外设） | 焦点 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 按本表 Pin Definitions 复核复用/电平；POWER_CLOCK_IRQn（nRF52833-DK） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52833-DK · 
 * 主题: 看门狗与低功耗定时引脚 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(20);
    nrf_gpio_pin_set(20);
    nrf_gpio_cfg_input(23, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

## 使用与核验建议

本篇面向 nRF52（nRF52833-DK）的「看门狗与低功耗定时引脚」场景，先锁定焦点资源 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 与 P0.05–P0.08（GPIOTE/普通 IO），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/未初始化时钟访问）。
- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗与低功耗定时引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「看门狗与低功耗定时引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52833-DK）：围绕「看门狗与低功耗定时引脚」在 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 上搭建最小测试，记录 `nrfutil device list` 的输出，并查验 `GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）` 的读回值。
- 任务 B：以 P0.05–P0.08（GPIOTE/普通 IO） 作交叉比对，对照 `TIMER_CC[0–3]` 与 `GPIOTE_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52833-DK
# 主题: 看门狗与低功耗定时引脚 | 焦点: P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：口径：适用 nRF52833-DK，主题「看门狗与低功耗定时引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-017.md)

---

**上一篇**：[nRF52 引脚映射速查表：定时器输入捕获/编码器引脚（nRF52832-DK](./r02-nrf52-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：电机驱动/舵机 PWM 引脚（Seeed XIAO nRF52840](./r02-nrf52-pinout-017.md)
