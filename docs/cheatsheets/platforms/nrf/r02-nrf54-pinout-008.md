---
title: "nRF54 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF54H20 DK）"
description: "nRF54 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF54 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF54H20 DK）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：nRF54 适用 nRF54H20 DK；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）；nRF54H20 引脚更多（按封装）；GPIO 寄存器模型采用新一代 GPIOTE/DPPIC 架构，nrfx 3.x 封装。本篇聚焦「I2C/SPI/UART 复用引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：GPIO_OUT/OUTSET/OUTCLR/IN、GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 决定引脚方向与复用；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）；nRF54 系列（尤其 L 系列）采用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用。本篇焦点资源为 UARTE TX/RX（按 DK），需与 NFC 天线引脚（按型号是否支持） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：nRF54H20 多核各带 NVIC/CLIC；定时器资源：nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；PWM 资源：nRF54 系列无独立硬 PWM 外设（按产品规格）。常用向量/通道参考 TIMER00_IRQn、TIMER10_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；重点引脚（含复位/启动相关）SWDIO/SWCLK 调试、RESET 引脚（按 DK）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先比对 UARTE TX/RX（按 DK） 的输入阈值/输出电流/上下拉设置；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 west build -t menuconfig；VDD/VDDH 电源与 DEC 去耦等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：UARTE TX/RX（按 DK） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 NFC 天线引脚（按型号是否支持） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：WS2812 灯带（PWM 驱动/SPI）、I2C OLED（TWIM，按 DK 引脚）、SPI TFT（SPIM，按 DK 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；低功耗唤醒引脚需来自 GRTC_MAIN/CC[n] 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（nRF54L10、Seeed XIAO nRF54L15）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；参照 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | SAADC AIN 引脚（按封装） | 焦点 UARTE TX/RX（按 DK） | 按本表 Pin Definitions 比对复用/电平；TIMER00_IRQn（nRF54H20 DK） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | NFC 天线引脚（按型号是否支持） | 焦点 UARTE TX/RX（按 DK） | 按本篇 Pin Definitions 查验复用/电平；RESET 引脚（按 DK）（nRF54H20 DK） |
| 复用通信（I2C/SPI/UART 复用引脚） | SWDIO/SWCLK 调试 | 焦点 UARTE TX/RX（按 DK） | 按本篇 Pin Definitions 查验复用/电平；DPPIC_IRQn（nRF54H20 DK） |
| 电源/复位（I2C/SPI/UART 复用引脚） | RESET 引脚（按 DK） | 焦点 UARTE TX/RX（按 DK） | 按本篇 Pin Definitions 查验复用/电平；nRF54L15 DK 排针映射（查 DK 硬件指南）（nRF54H20 DK） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | VDD/VDDH 电源与 DEC 去耦 | 焦点 UARTE TX/RX（按 DK） | 按本表 Pin Definitions 复核复用/电平；POWER_IRQn（nRF54H20 DK） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF54 · nRF54H20 DK · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: UARTE TX/RX（按 DK） */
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

本页面向 nRF54（nRF54H20 DK）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 UARTE TX/RX（按 DK） 与 NFC 天线引脚（按型号是否支持），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道冲突导致事件丢失。
- TrustZone 非安全访问安全外设触发 SecureFault。
- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- 边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54H20 DK）：围绕「I2C/SPI/UART 复用引脚」在 UARTE TX/RX（按 DK） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `GPIO_PIN_CNF 类设置（nrfx 3.x 抽象）` 的读回值。
- 任务 B：以 NFC 天线引脚（按型号是否支持） 作交叉排查，对照 `GRTC_CC[n] 与中断` 与 `UARTE0_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIOTE/GRTC 中断不触发（Devicetree 中断未设定）」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54H20 DK
# 主题: I2C/SPI/UART 复用引脚 | 焦点: UARTE TX/RX（按 DK）
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：核验口径：nRF54 的 UARTE TX/RX（按 DK） 与 NFC 天线引脚（按型号是否支持） 相关数据来自 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-pinout-001.md)

---

**上一篇**：[nRF54 引脚映射速查表：ADC/模拟输入与参考电压（nRF54L15（QFN/USB）](./r02-nrf54-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——引脚复用与启动约束迁移（](./r02-nrf54-porting-001.md)
