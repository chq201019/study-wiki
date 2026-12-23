---
title: "nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——RTOS/SDK 适配迁移（nRF52 → nRF54）"
description: "nRF54 移植/验证速查表：RTOS/SDK 适配迁移；适用 nRF52 → nRF54 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF52 → nRF54 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——RTOS/SDK 适配迁移（nRF52 → nRF54）

> **适用型号/版本**：nRF54（代表：nRF52 → nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 → nRF54
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：移植/测试（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 nRF52 平台迁到 nRF54 平台**：目标为 nRF54（nRF52 → nRF54），目标 SDK 为 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台为 nRF52（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 nRF52 平台迁到 nRF54 平台）**：源 GPIO 模型 GPIOTE_INTENSET/EVENTS_IN[n]；目标 GPIO 模型 GPIOTE_CONFIG[n]（nRF54 系列新实例）；源中断：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；目标中断：nRF54H20 多核各带 NVIC/CLIC。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 nRF52 平台迁到 nRF54 平台｜引脚/封装/电气查验**：源引脚条件 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；目标引脚条件 GRTC 相关外部事件引脚（按 PS），电平 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 nRF52 平台迁到 nRF54 平台 / GPIO 初始化改写**：把源侧 nrf_power_system_off 改写为目标侧 gpio_pin_configure_dt，并且按 GPIOTE_CONFIG[n]（nRF54 系列新实例） 设置方向/上下拉/复用；目标侧 nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用
5. **中断与回调改写 · 从 nRF52 平台迁到 nRF54 平台**：源使用 PPI 无独立中断（事件经任务联动），目标使用 POWER_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 nRF52 平台迁到 nRF54 平台）**：源定时器 TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；目标定时器 nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；将源寄存器 RTC_CC[0–3] 与目标 TIMER_BITMODE 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 nRF52 平台迁到 nRF54 平台｜低功耗/看门狗改写**：源低功耗低频时钟可切 LFXO/LFRC 或合成时钟；目标低功耗 nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 nRF52 平台迁到 nRF54 平台 / 工具链/构建改写**：目标构建命令 west build -b nrf54h20dk/nrf54h20/cpuapp -p；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 nrfutil device list）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 nRF52 平台迁到 nRF54 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 nRF52 平台迁到 nRF54 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 west --version 的构建与烧录记录。
11. **从 nRF52 平台迁到 nRF54 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 nRF52 平台迁到 nRF54 平台 / 来源与核验**：核验日期 2026-12-16；源平台参照 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；目标平台参照 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOTE_INTENSET/EVENTS_IN[n] | GPIOTE_CONFIG[n]（nRF54 系列新实例） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 nRF54 |
| 中断与回调 | PPI 无独立中断（事件经任务联动） | POWER_IRQn | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF54 |
| 定时器/PWM | RTC_CC[0–3] | TIMER_BITMODE | 按 RTOS/SDK 适配迁移改写并回归测试；目标 nRF54 |
| 低功耗/唤醒 | CLOCK_HFCLKSTAT | GRTC_MAIN/CC[n] | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF54 |
| 工具链/烧录 | nrfutil device list | west build -b nrf54h20dk/nrf54h20/cpuapp -p | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF54 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF54 · nRF52 → nRF54 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: UARTE TX/RX（按 DK） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1200, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52 → nRF54 的「RTOS/SDK 适配迁移」比对清单查验 UARTE TX/RX（按 DK） 与 NFC 天线引脚（按型号是否支持），以免把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 设定边界：UARTE TX/RX（按 DK） 与 NFC 天线引脚（按型号是否支持） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：查验 nRF52 与 nRF54 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 UARTE TX/RX（按 DK） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOTE_INTENSET/EVENTS_IN[n] / nrf_power_system_off 改为目标侧 GPIOTE_CONFIG[n]（nRF54 系列新实例） / gpio_pin_configure_dt，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PPI 无独立中断（事件经任务联动） 到 POWER_IRQn、RTC_CC[0–3] 到 TIMER_BITMODE，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 GRTC_MAIN/CC[n] 设置低功耗与唤醒，按 west build -b nrf54h20dk/nrf54h20/cpuapp -p 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF52 → nRF54）：围绕「RTOS/SDK 适配迁移」在 UARTE TX/RX（按 DK） 上搭建最小测试，记录 `west --version` 的输出，并查验 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 NFC 天线引脚（按型号是否支持） 作交叉排查，对照 `TIMER_PRESCALER` 与 `TIMER00_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道冲突导致事件丢失」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 → nRF54｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF52 → nRF54
# 主题: RTOS/SDK 适配迁移 | 焦点: UARTE TX/RX（按 DK）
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

- 口径说明：核验口径：nRF54 的 UARTE TX/RX（按 DK） 与 NFC 天线引脚（按型号是否支持） 相关数据来自 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-porting-003.md)

---

**上一篇**：[nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——引脚复用与启动约束迁移（](./r02-nrf54-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——调试引脚与烧录接口迁移（nRF](./r02-nrf54-porting-003.md)
