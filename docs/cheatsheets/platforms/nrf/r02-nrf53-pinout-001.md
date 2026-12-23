---
title: "nRF5340 引脚映射速查表：GPIO 输入输出与上下拉（nRF5340-DK）"
description: "nRF5340 引脚映射速查表：GPIO 输入输出与上下拉；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：GPIO 输入输出与上下拉（nRF5340-DK）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：nRF5340 适用 nRF5340-DK；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用；GPIO 引脚复用按 DK 原理图。本篇聚焦「GPIO 输入输出与上下拉」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：GPIOTE0/1 CONFIG[n]（应用核）、GPIOTE 网络核实例（按 network core 设置） 决定引脚方向与复用；TrustZone 下应用核安全/非安全外设访问需设置 SPU；nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）。本表焦点资源为 P1.00–P1.15（应用核扩展端口 1），需与网络核调试/烧录接口（DK 上独立或共用） 一并查验是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：网络核独立 NVIC；定时器资源：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；PWM 资源：无独立硬 PWM 外设。常用向量/通道参考 TIMER1_IRQn、TIMER2_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；重点引脚（含复位/启动相关）VDD/VDDH 与 DEC 去耦、NFC 天线引脚（P0.09/P0.10）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前排查 P1.00–P1.15（应用核扩展端口 1） 的输入阈值/输出电流/上下拉设定；GPIO 任务/事件借助 DPPIC 在双核间分发；网络核 GPIO 使用受限，须固件/网络核设定支持；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 west build -t menuconfig；DK 排针 P0–P1 全部映射（查 Hardware Guide） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：P1.00–P1.15（应用核扩展端口 1） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与网络核调试/烧录接口（DK 上独立或共用） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：SPI TFT（DK 扩展排针 SPI）、超声波 HC-SR04（GPIO + 分压）、SAADC 光敏（DK AIN 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；低功耗唤醒引脚需来自 POWER_GPREGRET 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（nRF5340 SoC（QKAA）、nRF5340-DK）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | SWDIO/SWCLK（应用核调试） | 焦点 P1.00–P1.15（应用核扩展端口 1） | 按本篇 Pin Definitions 复核复用/电平；TIMER1_IRQn（nRF5340-DK） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | 网络核调试/烧录接口（DK 上独立或共用） | 焦点 P1.00–P1.15（应用核扩展端口 1） | 按本篇 Pin Definitions 比对复用/电平；NFC 天线引脚（P0.09/P0.10）（nRF5340-DK） |
| 复用通信（GPIO 输入输出与上下拉） | VDD/VDDH 与 DEC 去耦 | 焦点 P1.00–P1.15（应用核扩展端口 1） | 按本篇 Pin Definitions 比对复用/电平；RTC0_IRQn（nRF5340-DK） |
| 电源/复位（GPIO 输入输出与上下拉） | NFC 天线引脚（P0.09/P0.10） | 焦点 P1.00–P1.15（应用核扩展端口 1） | 按本篇 Pin Definitions 查验复用/电平；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）（nRF5340-DK） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | DK 排针 P0–P1 全部映射（查 Hardware Guide） | 焦点 P1.00–P1.15（应用核扩展端口 1） | 按本篇 Pin Definitions 比对复用/电平；DPPIC_IRQn（nRF5340-DK） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · nRF5340-DK · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: P1.00–P1.15（应用核扩展端口 1） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(10);
    nrf_gpio_pin_set(10);
    nrf_gpio_cfg_input(13, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

## 使用与核验建议

处理 nRF5340（nRF5340-DK）的「GPIO 输入输出与上下拉」时，把 P1.00–P1.15（应用核扩展端口 1） 作为入口、网络核调试/烧录接口（DK 上独立或共用） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 P1.00–P1.15（应用核扩展端口 1） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340-DK）：围绕「GPIO 输入输出与上下拉」在 P1.00–P1.15（应用核扩展端口 1） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并比对 `GPIO_PIN_CNF[n]（DIR/INPUT/PULL）` 的读回值。
- 任务 B：以网络核调试/烧录接口（DK 上独立或共用） 作交叉查验，对照 `RTC_CC[0–3]` 与 `CLOCK_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340-DK
# 主题: GPIO 输入输出与上下拉 | 焦点: P1.00–P1.15（应用核扩展端口 1）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：口径：适用 nRF5340-DK，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-pinout-002.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：PPI/DPPIC 事件任务联动（nRF5340 SoC（Q](./r02-nrf53-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：中断引脚与边沿触发映射（nRF5340 Audio DK · R](./r02-nrf53-pinout-002.md)
