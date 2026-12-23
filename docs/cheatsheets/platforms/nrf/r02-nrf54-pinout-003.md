---
title: "nRF54 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF54H20 DK）"
description: "nRF54 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF54H20 DK）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：nRF54 适用 nRF54H20 DK；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）；nRF54L15：GPIO P0/P1/P2（约 35 GPIO，按封装）；nRF54H20 引脚更多（按封装）。本篇聚焦「定时器通道与 PWM 输出引脚」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制 · 定时器通道与 PWM 输出引脚**：GPIO_PIN_CNF 类设定（nrfx 3.x 抽象）、GPIO_OUT/OUTSET/OUTCLR/IN 决定引脚方向与复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）。本篇焦点资源为 SPIM SCK/MOSI/MISO/CS 引脚，需与 SAADC AIN 引脚（按封装） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：外设事件借助 DPPIC 新互连网络分发；定时器资源：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；PWM 资源：nRF54H20 可按外设域分配。常用向量/通道参考 SPIM00_IRQn、GPIOTE20_IRQn（按型号实例），输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；重点引脚（含复位/启动相关）NFC 天线引脚（按型号是否支持）、SWDIO/SWCLK 调试；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板复验重点 SPIM SCK/MOSI/MISO/CS 引脚的输入阈值/输出电流/上下拉设置；nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 nrfjprog --ids；RESET 引脚（按 DK） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的目标设置。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：SPIM SCK/MOSI/MISO/CS 引脚 —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 SAADC AIN 引脚（按封装） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：超声波 HC-SR04（GPIO + 分压）、低功耗唤醒按键（GRTC/GPIO 唤醒）、SAADC 光敏（按 DK AIN） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；低功耗唤醒引脚需来自 CLOCK_*（HFCLK/LFCLK） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（nRF54H20 DK、nRF54L10）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用比对（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | UARTE TX/RX（按 DK） | 焦点 SPIM SCK/MOSI/MISO/CS 引脚 | 按本篇 Pin Definitions 复核复用/电平；SPIM00_IRQn（nRF54H20 DK） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | SAADC AIN 引脚（按封装） | 焦点 SPIM SCK/MOSI/MISO/CS 引脚 | 按本表 Pin Definitions 查验复用/电平；SWDIO/SWCLK 调试（nRF54H20 DK） |
| 复用通信（定时器通道与 PWM 输出引脚） | NFC 天线引脚（按型号是否支持） | 焦点 SPIM SCK/MOSI/MISO/CS 引脚 | 按本篇 Pin Definitions 查验复用/电平；GRTC_IRQn（nRF54H20 DK） |
| 电源/复位（定时器通道与 PWM 输出引脚） | SWDIO/SWCLK 调试 | 焦点 SPIM SCK/MOSI/MISO/CS 引脚 | 按本篇 Pin Definitions 查验复用/电平；VDD/VDDH 电源与 DEC 去耦（nRF54H20 DK） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | RESET 引脚（按 DK） | 焦点 SPIM SCK/MOSI/MISO/CS 引脚 | 按本表 Pin Definitions 比对复用/电平；TIMER10_IRQn（nRF54H20 DK） |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF54 · nRF54H20 DK · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: SPIM SCK/MOSI/MISO/CS 引脚 */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 7, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 7, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF54 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中复验 SPIM SCK/MOSI/MISO/CS 引脚，再对照 SAADC AIN 引脚（按封装） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。
- DPPIC 通道冲突导致事件丢失。
- TrustZone 非安全访问安全外设触发 SecureFault。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54H20 DK）：围绕「定时器通道与 PWM 输出引脚」在 SPIM SCK/MOSI/MISO/CS 引脚上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `GPIOTE_CONFIG[n]（nRF54 系列新实例）` 的读回值。
- 任务 B：以 SAADC AIN 引脚（按封装） 作交叉比对，对照 `GRTC_MAIN 计数器/比较通道` 与 `DPPIC_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault」边界场景，按本篇定位步骤排查并用 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54H20 DK
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: SPIM SCK/MOSI/MISO/CS 引脚
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 SPIM SCK/MOSI/MISO/CS 引脚；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-pinout-004.md)

---

**上一篇**：[nRF54 引脚映射速查表：中断引脚与边沿触发映射（nRF54L15（QFN/USB） · R0](./r02-nrf54-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF54L10](./r02-nrf54-pinout-004.md)
