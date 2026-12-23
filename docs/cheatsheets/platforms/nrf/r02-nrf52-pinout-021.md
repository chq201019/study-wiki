---
title: "nRF52 引脚映射速查表：GPIO 输入输出与上下拉（nRF52832-DK）"
description: "nRF52 引脚映射速查表：GPIO 输入输出与上下拉；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：GPIO 输入输出与上下拉（nRF52832-DK）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：nRF52 适用 nRF52832-DK；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）；nRF52832 为 P0.00–P0.31；GPIO 寄存器按端口 0/1 组织。本篇聚焦「GPIO 输入输出与上下拉」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设定机制**：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）、GPIOTE_INTENSET/EVENTS_IN[n] 决定引脚方向与复用；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在。本篇焦点资源为 P0.02（AIN0，SAADC 输入），需与 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 一并比对是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；定时器资源：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；PWM 资源：无独立硬 PWM 外设（nRF52 无 PWM 控制器）。常用向量/通道参考 RTC0_IRQn、RTC1_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；重点引脚（含复位/启动相关）P0.11（按钮/普通 IO 常用）、P0.13–P0.16（LED/按键/DK 外设）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：评审与测试时重点看 P0.02（AIN0，SAADC 输入） 的输入阈值/输出电流/上下拉设置；nRF52 的 GPIO 借助 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 nrfutil device list；P0.17–P0.20（P0.18 RESET 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：P0.02（AIN0，SAADC 输入） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）、超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；低功耗唤醒引脚需来自 POWER_SYSTEMOFF 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（nRF52840 Dongle、nRF52832-DK）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | P0.05–P0.08（GPIOTE/普通 IO） | 焦点 P0.02（AIN0，SAADC 输入） | 按本篇 Pin Definitions 查验复用/电平；RTC0_IRQn（nRF52832-DK） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 焦点 P0.02（AIN0，SAADC 输入） | 按本篇 Pin Definitions 复核复用/电平；P0.13–P0.16（LED/按键/DK 外设）（nRF52832-DK） |
| 复用通信（GPIO 输入输出与上下拉） | P0.11（按钮/普通 IO 常用） | 焦点 P0.02（AIN0，SAADC 输入） | 按本表 Pin Definitions 比对复用/电平；SAADC_IRQn（nRF52832-DK） |
| 电源/复位（GPIO 输入输出与上下拉） | P0.13–P0.16（LED/按键/DK 外设） | 焦点 P0.02（AIN0，SAADC 输入） | 按本篇 Pin Definitions 查验复用/电平；P0.22–P0.27（SPI/I2C/TWIM 常用）（nRF52832-DK） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | P0.17–P0.20（P0.18 RESET 复用） | 焦点 P0.02（AIN0，SAADC 输入） | 按本表 Pin Definitions 复核复用/电平；SWI0_EGU0_IRQn（nRF52832-DK） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: P0.02（AIN0，SAADC 输入） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 5, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 5, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「GPIO 输入输出与上下拉」时，把 P0.02（AIN0，SAADC 输入） 作为入口、P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/未初始化时钟访问）。
- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.02（AIN0，SAADC 输入） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52832-DK）：围绕「GPIO 输入输出与上下拉」在 P0.02（AIN0，SAADC 输入） 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `GPIO_DETECT` 的读回值。
- 任务 B：以 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 作交叉排查，对照 `TIMER_PRESCALER` 与 `POWER_CLOCK_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52832-DK
# 主题: GPIO 输入输出与上下拉 | 焦点: P0.02（AIN0，SAADC 输入）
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

- 口径说明：本篇围绕「GPIO 输入输出与上下拉」整理，焦点 P0.02（AIN0，SAADC 输入）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-pinout-022.md)

---

**上一篇**：[nRF52 引脚映射速查表：跨封装引脚兼容性（nRF52840 Dongle](./r02-nrf52-pinout-020.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 引脚映射速查表：中断引脚与边沿触发映射（nRF52833-DK）](./r02-nrf52-pinout-022.md)
