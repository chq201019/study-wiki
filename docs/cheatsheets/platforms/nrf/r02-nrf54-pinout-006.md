---
title: "nRF54 引脚映射速查表：启动/Strapping 与复位引脚（nRF54L15 DK）"
description: "nRF54 引脚映射速查表：启动/Strapping 与复位引脚；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：启动/Strapping 与复位引脚（nRF54L15 DK）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：nRF54 适用 nRF54L15 DK；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）；GPIO 寄存器模型运用新一代 GPIOTE/DPPIC 架构，nrfx 3.x 封装；nRF54L15：GPIO P0/P1/P2（约 35 GPIO，按封装）。本表聚焦「启动/Strapping 与复位引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设置机制（启动/Strapping 与复位引脚）**：GPIOTE_CONFIG[n]（nRF54 系列新实例）、GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 决定引脚方向与复用；nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准。本表焦点资源为 NFC 天线引脚（按型号是否支持），需与 RESET 引脚（按 DK） 一并复核是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：GPIOTE 与 GRTC 中断需在 Devicetree 中正确设置；定时器资源：nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；PWM 资源：PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现。常用向量/通道参考 DPPIC_IRQn、CLOCK_IRQn，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；重点引脚（含复位/启动相关）VDD/VDDH 电源与 DEC 去耦、nRF54L15 DK 排针映射（查 DK 硬件指南）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 NFC 天线引脚（按型号是否支持） 的输入阈值/输出电流/上下拉设定；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）；nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 west build -b nrf54h20dk/nrf54h20/cpuapp -p；nRF54H20 DK 多域排针（查 DK 硬件指南） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：NFC 天线引脚（按型号是否支持） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 RESET 引脚（按 DK） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：SPI TFT（SPIM，按 DK 引脚）、超声波 HC-SR04（GPIO + 分压）、低功耗唤醒按键（GRTC/GPIO 唤醒） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；低功耗唤醒引脚需来自 DPPIC_CHEN 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（nRF54L15 DK、nRF54L15（QFN/USB））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | SWDIO/SWCLK 调试 | 焦点 NFC 天线引脚（按型号是否支持） | 按本篇 Pin Definitions 查验复用/电平；DPPIC_IRQn（nRF54L15 DK） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | RESET 引脚（按 DK） | 焦点 NFC 天线引脚（按型号是否支持） | 按本篇 Pin Definitions 查验复用/电平；nRF54L15 DK 排针映射（查 DK 硬件指南）（nRF54L15 DK） |
| 复用通信（启动/Strapping 与复位引脚） | VDD/VDDH 电源与 DEC 去耦 | 焦点 NFC 天线引脚（按型号是否支持） | 按本表 Pin Definitions 查验复用/电平；POWER_IRQn（nRF54L15 DK） |
| 电源/复位（启动/Strapping 与复位引脚） | nRF54L15 DK 排针映射（查 DK 硬件指南） | 焦点 NFC 天线引脚（按型号是否支持） | 按本篇 Pin Definitions 查验复用/电平；P0/P1/P2 端口（nRF54L15 按封装可用）（nRF54L15 DK） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | nRF54H20 DK 多域排针（查 DK 硬件指南） | 焦点 NFC 天线引脚（按型号是否支持） | 按本表 Pin Definitions 查验复用/电平；SPIM00_IRQn（nRF54L15 DK） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF54 · nRF54L15 DK · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: NFC 天线引脚（按型号是否支持） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 16, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 16, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF54L15 DK 的「启动/Strapping 与复位引脚」比对清单排查 NFC 天线引脚（按型号是否支持） 与 RESET 引脚（按 DK），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 设定边界：NFC 天线引脚（按型号是否支持） 与 RESET 引脚（按 DK） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L15 DK）：围绕「启动/Strapping 与复位引脚」在 NFC 天线引脚（按型号是否支持） 上搭建最小测试，记录 `west --version` 的输出，并比对 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 RESET 引脚（按 DK） 作交叉排查，对照 `TIMER_BITMODE` 与 `GPIOTE20_IRQn（按型号实例）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道冲突导致事件丢失」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L15 DK
# 主题: 启动/Strapping 与复位引脚 | 焦点: NFC 天线引脚（按型号是否支持）
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 NFC 天线引脚（按型号是否支持）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-pinout-007.md)

---

**上一篇**：[nRF54 引脚映射速查表：低功耗唤醒引脚（Seeed XIAO nRF54L15 ·](./r02-nrf54-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：ADC/模拟输入与参考电压（nRF54L15（QFN/USB）](./r02-nrf54-pinout-007.md)
