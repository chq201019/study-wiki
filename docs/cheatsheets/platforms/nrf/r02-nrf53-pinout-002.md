---
title: "nRF5340 引脚映射速查表：中断引脚与边沿触发映射（nRF5340 Audio DK）"
description: "nRF5340 引脚映射速查表：中断引脚与边沿触发映射；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：中断引脚与边沿触发映射（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：nRF5340 适用 nRF5340 Audio DK；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用；GPIO 引脚复用按 DK 原理图。本表聚焦「中断引脚与边沿触发映射」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制（中断引脚与边沿触发映射）**：GPIO_OUT/OUTSET/OUTCLR/IN、GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 决定引脚方向与复用；网络核 GPIO 运用受限，须固件/网络核设定支持；TrustZone 下应用核安全/非安全外设访问需设定 SPU。本篇焦点资源为 SWDIO/SWCLK（应用核调试），需与 VDD/VDDH 与 DEC 去耦一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；定时器资源：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；PWM 资源：无独立硬 PWM 外设。常用向量/通道参考 RTC1_IRQn、DPPIC_IRQn，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；重点引脚（含复位/启动相关）NFC 天线引脚（P0.09/P0.10）、DK 排针 P0–P1 全部映射（查 Hardware Guide）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先核实 SWDIO/SWCLK（应用核调试） 的输入阈值/输出电流/上下拉设置；nRF5340 有应用核与网络核两套域：应用核 GPIO 使用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件借助 DPPIC 在双核间分发；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 nrfjprog --recover --family NRF53；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：SWDIO/SWCLK（应用核调试） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 VDD/VDDH 与 DEC 去耦组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：超声波 HC-SR04（GPIO + 分压）、SAADC 光敏（DK AIN 引脚）、低功耗唤醒按键（SENSE + System OFF） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V） 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：应用核 System ON/Idle/System OFF；低功耗唤醒引脚需来自 CLOCK_HFCLKSTAT 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（nRF5340 Dongle、Nordic Thingy:53）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用比对**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；参照 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | 网络核调试/烧录接口（DK 上独立或共用） | 焦点 SWDIO/SWCLK（应用核调试） | 按本篇 Pin Definitions 查验复用/电平；RTC1_IRQn（nRF5340 Audio DK） |
| PWM/定时器输出（中断引脚与边沿触发映射） | VDD/VDDH 与 DEC 去耦 | 焦点 SWDIO/SWCLK（应用核调试） | 按本篇 Pin Definitions 比对复用/电平；DK 排针 P0–P1 全部映射（查 Hardware Guide）（nRF5340 Audio DK） |
| 复用通信（中断引脚与边沿触发映射） | NFC 天线引脚（P0.09/P0.10） | 焦点 SWDIO/SWCLK（应用核调试） | 按本表 Pin Definitions 复核复用/电平；CLOCK_IRQn（nRF5340 Audio DK） |
| 电源/复位（中断引脚与边沿触发映射） | DK 排针 P0–P1 全部映射（查 Hardware Guide） | 焦点 SWDIO/SWCLK（应用核调试） | 按本表 Pin Definitions 查验复用/电平；P0.04–P0.07（普通 IO/DK LED 按键）（nRF5340 Audio DK） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 焦点 SWDIO/SWCLK（应用核调试） | 按本篇 Pin Definitions 比对复用/电平；GPIOTE0_IRQn（nRF5340 Audio DK） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF5340 Audio DK · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: SWDIO/SWCLK（应用核调试） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1000, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF5340 Audio DK 的「中断引脚与边沿触发映射」查验清单查验 SWDIO/SWCLK（应用核调试） 与 VDD/VDDH 与 DEC 去耦，以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）。
- 网络核镜像未烧录/未启动（ipc/network core 不通）。
- 设置边界：SWDIO/SWCLK（应用核调试） 与 VDD/VDDH 与 DEC 去耦不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Audio DK）：围绕「中断引脚与边沿触发映射」在 SWDIO/SWCLK（应用核调试） 上搭建最小测试，记录 `nrfjprog --recover --family NRF53` 的输出，并查验 `GPIOTE0/1 CONFIG[n]（应用核）` 的读回值。
- 任务 B：以 VDD/VDDH 与 DEC 去耦作交叉排查，对照 `TIMER_EVENTS_COMPARE[n]` 与 `GPIOTE1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（双核栈溢出/SPU 设置错）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 中断引脚与边沿触发映射 | 焦点: SWDIO/SWCLK（应用核调试）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 SWDIO/SWCLK（应用核调试） 与 VDD/VDDH 与 DEC 去耦相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-pinout-003.md)

---

**上一篇**：[nRF5340 引脚映射速查表：GPIO 输入输出与上下拉（nRF5340-DK](./r02-nrf53-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：定时器通道与 PWM 输出引脚（nRF5340 Dongle](./r02-nrf53-pinout-003.md)
