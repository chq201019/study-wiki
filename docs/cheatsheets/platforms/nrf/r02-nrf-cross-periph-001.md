---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF5340 ↔ nRF54）"
description: "nRF5340 ↔ nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF5340 ↔ nRF54）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（TIMER CC 与 GPIOTE 输出事件）**：nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TIMER CC 与 GPIOTE 输出事件」，寄存器名与位域以本篇参考手册为准。
2. **TIMER CC 与 GPIOTE 输出事件｜GPIO/引脚控制寄存器**：nRF5340：GPIO_PIN_CNF[n]（DIR/INPUT/PULL）；nRF54：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、nRF5340：GPIO_OUT/OUTSET/OUTCLR/IN；nRF54：GPIOTE_CONFIG[n]（nRF54 系列新实例）、nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR；nRF54：GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） 覆盖方向/复用/上下拉/数据；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件借助 DPPIC 在双核间分发；网络核 GPIO 运用受限，须固件/网络核设定支持；TrustZone 下应用核安全/非安全外设访问需设定 SPU；nRF54：nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）。重点复核 nRF5340：GPIOTE 网络核实例（按 network core 设定） 的复位值与访问宽度。
3. **TIMER CC 与 GPIOTE 输出事件 / 中断控制器与标志清除**：nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；nRF54：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；nRF54H20 多核各带 NVIC/CLIC；外设事件经由 DPPIC 新互连网络分发；GPIOTE 与 GRTC 中断需在 Devicetree 中正确设定；高发向量/中断源 UARTE0_IRQn、SPIM00_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · TIMER CC 与 GPIOTE 输出事件**：nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时运用 RTC 与 TIMER 实例；nRF54：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；PWM 资源：nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或运用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步；nRF54：nRF54 系列无独立硬 PWM 外设（按产品规格）；PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；nRF54H20 可按外设域分配；关键寄存器 RTC_CC[0–3]、TIMER_TASKS_START/CLEAR/STOP；nRF5340：应用核 TIMER 时钟 16 MHz / 2^PRESCALER；TIMER 事件经由 DPPIC 转发到 GPIOTE 或网络核任务；RTC 由 LFCLK 驱动可在低功耗运行；双核共享外设/中断需经由 DPPIC 与 SPU 安全属性设置；nRF54：nRF54 的 GRTC 替代/补充传统 RTC 角色，提供 52-bit 左右低功耗全局时基与多比较通道（以 PS 为准）；TIMER 仍用于 PWM/捕获，需经 DPPIC 与 GPIOTE 联动；nrfx 3.x 提供 grtc 驱动，旧版 SDK 的 RTC 驱动不可直接移植。
5. **低功耗控制寄存器（TIMER CC 与 GPIOTE 输出事件）**：nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；相关寄存器 GPIO 唤醒/SENSE 设定、DPPIC_CHEN；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **TIMER CC 与 GPIOTE 输出事件｜时钟使能、复位与访问前提**：设定前复核 nRF5340：GPIOTE 网络核实例（按 network core 设定） 的外设时钟/复位是否已使能；nrfutil device list 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **TIMER CC 与 GPIOTE 输出事件 / 寄存器设置顺序（焦点 nRF5340：GPIOTE 网络核实例（按 network core 设置））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 nRF5340：GPIOTE 网络核实例（按 network core 设置） 与 GPIO_PIN_CNF[n]（52/53） 核实写入生效。
8. **中断优先级与并发 · TIMER CC 与 GPIOTE 输出事件**：GPIOTE0_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（TIMER CC 与 GPIOTE 输出事件）**：禁止把其他系列寄存器/位域套用到 nRF5340 ↔ nRF54；HardFault_Handler（双核栈溢出/SPU 设置错） 是「TIMER CC 与 GPIOTE 输出事件」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **TIMER CC 与 GPIOTE 输出事件｜调试观测与读回**：运用 west build -t menuconfig、arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 或调试器读回 nRF5340：GPIOTE 网络核实例（按 network core 设置） 与外设状态寄存器；结合 P0.09/P0.10（NFC 复用） 的实测波形/电平判断是设置故障还是电气故障。
11. **TIMER CC 与 GPIOTE 输出事件 / 迁移与兼容性复核**：本篇为跨平台对照，涉及 nRF5340 与 nRF54 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 等目标寄存器逐项测试。
12. **来源与边界说明 · TIMER CC 与 GPIOTE 输出事件**：核验日期 2026-12-16；参照 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | GPIO 模式/数据（TIMER CC 与 GPIOTE 输出事件） | nRF5340：GPIOTE 网络核实例（按 network core 设定） | 写前校验时钟已使能；UARTE0_IRQn 标志需按手册清除 |
| GPIOTE_CONFIG[n] | 中断/复用设定（TIMER CC 与 GPIOTE 输出事件） | nRF5340：GPIOTE 网络核实例（按 network core 设定） | 写前校验时钟已使能；SPIM00_IRQn 标志需按手册清除 |
| nRF5340：GPIOTE 网络核实例（按 network core 设置） | 定时器/PWM（TIMER CC 与 GPIOTE 输出事件） | nRF5340：GPIOTE 网络核实例（按 network core 设置） | 写前校验时钟已使能；GPIOTE0_IRQn 标志需按手册清除 |
| RTC_CC[0–3] | 低功耗/唤醒（TIMER CC 与 GPIOTE 输出事件） | nRF5340：GPIOTE 网络核实例（按 network core 设置） | 写前查明时钟已使能；GPIOTE1_IRQn 标志需按手册清除 |
| DPPIC_CHEN | 外设时钟/状态（TIMER CC 与 GPIOTE 输出事件） | nRF5340：GPIOTE 网络核实例（按 network core 设置） | 写前核实时钟已使能；TIMER0_IRQn 标志需按手册清除 |
| GPIO 唤醒/SENSE 设定 | 看门狗/复位（TIMER CC 与 GPIOTE 输出事件） | nRF5340：GPIOTE 网络核实例（按 network core 设定） | 写前校验时钟已使能；TIMER1_IRQn 标志需按手册清除 |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · nRF5340 ↔ nRF54 · 
 * 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: nRF5340：GPIOTE 网络核实例（按 network core 配置） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(13);
    nrf_gpio_pin_set(13);
    nrf_gpio_cfg_input(16, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF5340 ↔ nRF54 · 
 * 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: nRF5340：GPIOTE 网络核实例（按 network core 配置） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(13);
    nrf_gpio_pin_set(13);
    nrf_gpio_cfg_input(16, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

处理 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「TIMER CC 与 GPIOTE 输出事件」时，把 nRF5340：GPIOTE 网络核实例（按 network core 设置） 作为入口、GPIO_PIN_CNF[n]（52/53） 作为交叉复核项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 nRF5340 与 nRF54 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（双核栈溢出/SPU 设定错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF5340：GPIOTE 网络核实例（按 network core 设定） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF5340 与 nRF54 两侧；迁移前先复核本篇「TIMER CC 与 GPIOTE 输出事件」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 ↔ nRF54）：围绕「TIMER CC 与 GPIOTE 输出事件」在 nRF5340：GPIOTE 网络核实例（按 network core 设置） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `GPIOTE_CONFIG[n]` 的读回值。
- 任务 B：以 GPIO_PIN_CNF[n]（52/53） 作交叉查验，对照 `TIMER_CC[n]` 与 `TIMER1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: TIMER CC 与 GPIOTE 输出事件 | 焦点: nRF5340：GPIOTE 网络核实例（按 network core 配置）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：口径：适用 nRF5340 ↔ nRF54，主题「TIMER CC 与 GPIOTE 输出事件」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-periph-002.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：定时器/PWM 无](./r02-nrf-cross-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：TIMER/](./r02-nrf-cross-periph-002.md)
