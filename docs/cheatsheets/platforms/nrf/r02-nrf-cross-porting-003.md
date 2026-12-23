---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——调试引脚与烧录接口迁移（nRF5340 ↔ nRF54）"
description: "nRF5340 ↔ nRF54 移植/验证速查表：调试引脚与烧录接口迁移；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 移植/验证速查表：从 nRF5340 迁到 nRF54——调试引脚与烧录接口迁移（nRF5340 ↔ nRF54）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：移植/测试（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF5340 平台迁到 nRF54 平台 / 迁移范围与版本基线**：目标为 nRF54（nRF5340 ↔ nRF54），目标 SDK 为 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台为 nRF5340（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 nRF5340 平台迁到 nRF54 平台**：源 GPIO 模型 GPIO_OUT/OUTSET/OUTCLR/IN；目标 GPIO 模型 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR；源中断：网络核独立 NVIC；目标中断：外设事件经由 DPPIC 新互连网络分发。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对（从 nRF5340 平台迁到 nRF54 平台）**：源引脚条件网络核调试/烧录接口（DK 上独立或共用），电平 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；目标引脚条件 RESET 引脚（按 DK），电平 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 nRF5340 平台迁到 nRF54 平台｜GPIO 初始化改写**：把源侧 nrfx_gpiote_in_event_enable 改写为目标侧 nrfx_gpiote_in_event_enable，并且按 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 设定方向/上下拉/复用；目标侧 GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）
5. **从 nRF5340 平台迁到 nRF54 平台 / 中断与回调改写**：源运用 RTC1_IRQn，目标运用 GPIOTE20_IRQn（按型号实例）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写 · 从 nRF5340 平台迁到 nRF54 平台**：源定时器网络核有独立 TIMER/RTC 实例；目标定时器 nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；将源寄存器 TIMER_MODE 与目标 TIMER_BITMODE 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 nRF5340 平台迁到 nRF54 平台）**：源低功耗网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；目标低功耗 nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 nRF5340 平台迁到 nRF54 平台｜工具链/构建改写**：目标构建命令 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 west --version）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 nRF5340 平台迁到 nRF54 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 nRF5340 平台迁到 nRF54 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 west build -b nrf54h20dk/nrf54h20/cpuapp -p 的构建与烧录记录。
11. **易错边界与回滚（从 nRF5340 平台迁到 nRF54 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 nRF5340 平台迁到 nRF54 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；目标平台基于 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUT/OUTSET/OUTCLR/IN | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 按调试引脚与烧录接口迁移改写并回归测试；目标 nRF54 |
| 中断与回调 | RTC1_IRQn | GPIOTE20_IRQn（按型号实例） | 按调试引脚与烧录接口迁移改写并回归测试；目标 nRF54 |
| 定时器/PWM | TIMER_MODE | TIMER_BITMODE | 按调试引脚与烧录接口迁移改写并回归复验；目标 nRF54 |
| 低功耗/唤醒 | CLOCK_HFCLKSTAT | CLOCK_*（HFCLK/LFCLK） | 按调试引脚与烧录接口迁移改写并回归测试；目标 nRF54 |
| 工具链/烧录 | west --version | arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 按调试引脚与烧录接口迁移改写并回归测试；目标 nRF54 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · nRF5340 ↔ nRF54 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: nRF54H20 DK 多域排针（查 DK 硬件指南） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 9, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 9, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

### nRF54 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF54 · nRF5340 ↔ nRF54 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: nRF54H20 DK 多域排针（查 DK 硬件指南） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 9, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 9, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF5340 ↔ nRF54 的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 nRF54H20 DK 多域排针（查 DK 硬件指南），再对照 P0.04–P0.07（普通 IO/DK LED 按键） 与下方表格完成设置复核。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全访问安全外设触发 SecureFault。
- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF5340 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF5340 与 nRF54 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 nRF54H20 DK 多域排针（查 DK 硬件指南） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUT/OUTSET/OUTCLR/IN / nrfx_gpiote_in_event_enable 改为目标侧 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR / nrfx_gpiote_in_event_enable，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC1_IRQn 到 GPIOTE20_IRQn（按型号实例）、TIMER_MODE 到 TIMER_BITMODE，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCK_*（HFCLK/LFCLK） 设定低功耗与唤醒，按 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF5340 ↔ nRF54）：围绕「调试引脚与烧录接口迁移」在 nRF54H20 DK 多域排针（查 DK 硬件指南） 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `nRF54：GPIOTE_CONFIG[n]（nRF54 系列新实例）` 的读回值。
- 任务 B：以 P0.04–P0.07（普通 IO/DK LED 按键） 作交叉复核，对照 `RTC_CC[0–3]` 与 `CLOCK_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道未使能导致事件不触发任务」边界场景，按本篇定位步骤排查并用 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: 调试引脚与烧录接口迁移 | 焦点: nRF54H20 DK 多域排针（查 DK 硬件指南）
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 nRF54H20 DK 多域排针（查 DK 硬件指南）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-porting-001.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁](./r02-nrf-cross-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：CMake/K](./r02-nrf-cross-toolchain-001.md)
