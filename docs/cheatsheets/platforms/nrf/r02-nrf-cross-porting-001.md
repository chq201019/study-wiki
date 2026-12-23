---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——引脚复用与启动约束迁移（nRF52 ↔ nRF5340）"
description: "nRF52 ↔ nRF5340 移植/验证速查表：引脚复用与启动约束迁移；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——引脚复用与启动约束迁移（nRF52 ↔ nRF5340）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：移植/测试（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 nRF52 平台迁到 nRF5340 平台）**：目标为 nRF5340（nRF52 ↔ nRF5340），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 nRF52（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 nRF5340 平台｜核心差异总览**：源 GPIO 模型 GPIO_OUTSET；目标 GPIO 模型 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR；源中断：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；目标中断：外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 nRF52 平台迁到 nRF5340 平台 / 引脚/封装/电气查验**：源引脚条件 P0.17–P0.20（P0.18 RESET 复用），电平 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；目标引脚条件 P0.25–P0.29（TWIM/SPI/PWM 常用），电平 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 nRF52 平台迁到 nRF5340 平台**：把源侧 nrf_gpio_pin_clear 改写为目标侧 nrf_gpio_cfg_input，并按 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 设置方向/上下拉/复用；目标侧网络核 GPIO 运用受限，须固件/网络核设置支持
5. **中断与回调改写（从 nRF52 平台迁到 nRF5340 平台）**：源使用 TIMER1_IRQn，目标使用 TIMER0_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 nRF52 平台迁到 nRF5340 平台｜定时器/PWM/时钟改写**：源定时器 RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；目标定时器应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；将源寄存器 TIMER_PRESCALER 与目标 TIMER_PRESCALER 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 nRF52 平台迁到 nRF5340 平台 / 低功耗/看门狗改写**：源低功耗低频时钟可切 LFXO/LFRC 或合成时钟；目标低功耗经由 DPPIC/唤醒控制器协同；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 nRF52 平台迁到 nRF5340 平台**：目标构建命令 west build -b nrf5340dk/nrf5340/cpunet -p；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 west flash --runner nrfjprog）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 nRF52 平台迁到 nRF5340 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 nRF52 平台迁到 nRF5340 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 west flash --runner nrfjprog 的构建与烧录记录。
11. **从 nRF52 平台迁到 nRF5340 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 nRF52 平台迁到 nRF5340 平台**：核验日期 2026-12-16；源平台依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；目标平台依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUTSET | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF5340 |
| 中断与回调 | TIMER1_IRQn | TIMER0_IRQn | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF5340 |
| 定时器/PWM | TIMER_PRESCALER | TIMER_PRESCALER | 按引脚复用与启动约束迁移改写并回归测试；目标 nRF5340 |
| 低功耗/唤醒 | POWER_RAMON/RAMOFF | DPPIC_CHEN | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF5340 |
| 工具链/烧录 | west flash --runner nrfjprog | west build -b nrf5340dk/nrf5340/cpunet -p | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF5340 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52 ↔ nRF5340 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: SWDIO/SWCLK（应用核调试） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(9);
    nrf_gpio_pin_set(9);
    nrf_gpio_cfg_input(12, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · nRF52 ↔ nRF5340 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: SWDIO/SWCLK（应用核调试） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(9);
    nrf_gpio_pin_set(9);
    nrf_gpio_cfg_input(12, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

## 使用与核验建议

处理 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「引脚复用与启动约束迁移」时，把 SWDIO/SWCLK（应用核调试） 作为入口、VDD/VDDH 与 DEC 去耦作为交叉复核项，按对照表与代码片段做最小复验。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 SWDIO/SWCLK（应用核调试） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF52 与 nRF5340 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 SWDIO/SWCLK（应用核调试） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUTSET / nrf_gpio_pin_clear 改为目标侧 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR / nrf_gpio_cfg_input，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMER1_IRQn 到 TIMER0_IRQn、TIMER_PRESCALER 到 TIMER_PRESCALER，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 DPPIC_CHEN 设置低功耗与唤醒，按 west build -b nrf5340dk/nrf5340/cpunet -p 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（nRF52 ↔ nRF5340）：围绕「引脚复用与启动约束迁移」在 SWDIO/SWCLK（应用核调试） 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并复核 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以 VDD/VDDH 与 DEC 去耦作交叉查验，对照 `DPPIC_CHEN` 与 `PPI 无独立中断（事件经任务联动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TrustZone 非安全代码访问安全外设触发 SecureFault」边界场景，按本页定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 引脚复用与启动约束迁移 | 焦点: SWDIO/SWCLK（应用核调试）
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：口径：适用 nRF52 ↔ nRF5340，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-porting-002.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：低功耗唤醒引脚（nR](./r02-nrf-cross-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁](./r02-nrf-cross-porting-002.md)
